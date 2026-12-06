package com.cardiacguard.sos

import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import kotlin.math.sqrt

/**
 * ShakeDetector monitors raw accelerometer data and identifies aggressive shaking patterns
 * typical of distress gestures while suppressing common motion noise (drops, walking, bumps).
 */
class ShakeDetector(
    private val onShakeDetected: () -> Unit,
    private val accelerationThresholdG: Float = 2.7f,
    private val requiredPeakCount: Int = 3,
    private val windowDurationMs: Long = 1800L
) : SensorEventListener {

    private val peakTimestamps = ArrayList<Long>()
    private var lastDirectionPositive = false
    private var hasInitialDirection = false

    override fun onSensorChanged(event: SensorEvent?) {
        if (event == null || event.sensor.type != Sensor.TYPE_ACCELEROMETER) return

        val ax = event.values[0]
        val ay = event.values[1]
        val az = event.values[2]

        // Calculate 3D Euclidean magnitude in m/s^2
        val magnitude = sqrt((ax * ax + ay * ay + az * az).toDouble()).toFloat()

        // Normalize to Earth gravity (g)
        val gForce = magnitude / SensorManager.GRAVITY_EARTH
        val dynamicG = kotlin.math.abs(gForce - 1.0f)

        val currentTime = System.currentTimeMillis()

        // Check if movement exceeds threshold
        if (dynamicG >= accelerationThresholdG) {
            val isPositive = ax + ay + az > 0

            // Register peak on directional reversal
            if (!hasInitialDirection || isPositive != lastDirectionPositive) {
                lastDirectionPositive = isPositive
                hasInitialDirection = true
                peakTimestamps.add(currentTime)

                // Prune timestamps older than windowDurationMs
                pruneOldPeaks(currentTime)

                // Trigger emergency callback if peak count reached
                if (peakTimestamps.size >= requiredPeakCount) {
                    peakTimestamps.clear()
                    onShakeDetected()
                }
            }
        } else {
            pruneOldPeaks(currentTime)
        }
    }

    private fun pruneOldPeaks(currentTime: Long) {
        val cutoff = currentTime - windowDurationMs
        while (peakTimestamps.isNotEmpty() && peakTimestamps.first() < cutoff) {
            peakTimestamps.removeAt(0)
        }
    }

    override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) {
        // No-op for high frequency accelerometer
    }
}
