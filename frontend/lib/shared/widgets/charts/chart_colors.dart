import 'package:flutter/material.dart';

class ChartColors {
  static const List<Color> palette = [
    Color(0xFF2563EB),
    Color(0xFF10B981),
    Color(0xFF8B5CF6),
    Color(0xFFF59E0B),
    Color(0xFFEF4444),
    Color(0xFF06B6D4),
    Color(0xFFEC4899),
    Color(0xFF84CC16),
    Color(0xFF6366F1),
    Color(0xFF14B8A6),
  ];

  static Color getColor(int index) {
    return palette[index % palette.length];
  }
}