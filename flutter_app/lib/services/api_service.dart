import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/predection_models.dart';

class ApiService {
  // Change this to your server IP
  // For Android Emulator: 10.0.2.2
  // For iOS Simulator: localhost
  // For Real Device: Your computer's IP address
  static const String baseUrl = 'http://localhost:5000';

  Future<List<String>> getSubjects() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/api/subjects'),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        if (data['success']) {
          return List<String>.from(data['subjects']);
        }
      }
      throw Exception('Failed to load subjects');
    } catch (e) {
      throw Exception('Connection error: $e');
    }
  }

  Future<NotePrediction> predictNote(String subject, double hours) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/api/predict-note'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({
          'subject': subject,
          'hours': hours,
        }),
      );

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        if (data['success']) {
          return NotePrediction.fromJson(data['data']);
        }
        throw Exception(data['error']);
      }
      throw Exception('Failed to predict note');
    } catch (e) {
      throw Exception('Connection error: $e');
    }
  }

  Future<HoursPrediction> predictHours(String subject, double targetNote) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/api/predict-hours'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({
          'subject': subject,
          'target_note': targetNote,
        }),
      );

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        if (data['success']) {
          return HoursPrediction.fromJson(data['data']);
        }
        throw Exception(data['error']);
      }
      throw Exception('Failed to predict hours');
    } catch (e) {
      throw Exception('Connection error: $e');
    }
  }

  Future<List<Exercise>> getExercises(String subject) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/api/exercises/${Uri.encodeComponent(subject)}'),
        headers: {'Content-Type': 'application/json'},
      );

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        if (data['success']) {
          return (data['exercises'] as List)
              .map((e) => Exercise.fromJson(e))
              .toList();
        }
      }
      throw Exception('Failed to load exercises');
    } catch (e) {
      throw Exception('Connection error: $e');
    }
  }
}