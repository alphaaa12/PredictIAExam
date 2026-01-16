import 'package:flutter/material.dart';
import 'package:flutter_animate/flutter_animate.dart';
import 'package:provider/provider.dart';
import '../services/api_service.dart';
import '../models/predection_models.dart';
import '../widgets/exercice_card.dart';

class SubjectsScreen extends StatefulWidget {
  const SubjectsScreen({super.key});

  @override
  State<SubjectsScreen> createState() => _SubjectsScreenState();
}

class _SubjectsScreenState extends State<SubjectsScreen> {
  List<String> subjects = [];
  bool isLoading = true;
  String? error;

  @override
  void initState() {
    super.initState();
    _loadSubjects();
  }

  Future<void> _loadSubjects() async {
    try {
      final apiService = context.read<ApiService>();
      final loadedSubjects = await apiService.getSubjects();
      setState(() {
        subjects = loadedSubjects;
        isLoading = false;
      });
    } catch (e) {
      setState(() {
        error = e.toString();
        isLoading = false;
      });
    }
  }

  void _showExercises(String subject) {
    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (_) => ExercisesScreen(subject: subject),
      ),
    );
  }

  IconData _getSubjectIcon(String subject) {
    final lowerSubject = subject.toLowerCase();
    if (lowerSubject.contains('big data')) return Icons.storage;
    if (lowerSubject.contains('cloud') || lowerSubject.contains('virtual')) {
      return Icons.cloud;
    }
    if (lowerSubject.contains('mobile')) return Icons.phone_android;
    if (lowerSubject.contains('machine learning')) return Icons.psychology;
    if (lowerSubject.contains('sécurité')) return Icons.security;
    if (lowerSubject.contains('web') || lowerSubject.contains('soa')) {
      return Icons.language;
    }
    if (lowerSubject.contains('anglais')) return Icons.translate;
    if (lowerSubject.contains('entrepreneur')) return Icons.business;
    if (lowerSubject.contains('professionnel')) return Icons.work;
    if (lowerSubject.contains('ionic') || lowerSubject.contains('vue')) {
      return Icons.code;
    }
    if (lowerSubject.contains('réparties')) return Icons.device_hub;
    return Icons.book;
  }

  Color _getSubjectColor(int index) {
    final colors = [
      Colors.blue,
      Colors.green,
      Colors.orange,
      Colors.purple,
      Colors.red,
      Colors.teal,
      Colors.indigo,
      Colors.pink,
      Colors.amber,
      Colors.cyan,
      Colors.deepOrange,
      Colors.lightBlue,
    ];
    return colors[index % colors.length];
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('All Subjects'),
        centerTitle: true,
        elevation: 0,
      ),
      body: isLoading
          ? const Center(child: CircularProgressIndicator())
          : error != null
              ? Center(child: Text('Error: $error'))
              : ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: subjects.length,
                  itemBuilder: (context, index) {
                    final subject = subjects[index];
                    final color = _getSubjectColor(index);
                    return Card(
                      margin: const EdgeInsets.only(bottom: 12),
                      elevation: 2,
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(12),
                      ),
                      child: ListTile(
                        contentPadding: const EdgeInsets.all(16),
                        leading: Container(
                          padding: const EdgeInsets.all(12),
                          decoration: BoxDecoration(
                            color: color.withOpacity(0.1),
                            borderRadius: BorderRadius.circular(12),
                          ),
                          child: Icon(
                            _getSubjectIcon(subject),
                            color: color,
                            size: 28,
                          ),
                        ),
                        title: Text(
                          subject,
                          style: const TextStyle(fontWeight: FontWeight.bold),
                        ),
                        subtitle: const Text('Tap to view exercises'),
                        trailing: Icon(
                          Icons.arrow_forward_ios,
                          color: Colors.grey[400],
                          size: 18,
                        ),
                        onTap: () => _showExercises(subject),
                      ),
                    )
                        .animate()
                        .fadeIn(delay: Duration(milliseconds: index * 50))
                        .slideX(begin: 0.2);
                  },
                ),
    );
  }
}

class ExercisesScreen extends StatefulWidget {
  final String subject;

  const ExercisesScreen({super.key, required this.subject});

  @override
  State<ExercisesScreen> createState() => _ExercisesScreenState();
}

class _ExercisesScreenState extends State<ExercisesScreen> {
  List<Exercise> exercises = [];
  bool isLoading = true;
  String? error;

  @override
  void initState() {
    super.initState();
    _loadExercises();
  }

  Future<void> _loadExercises() async {
    try {
      final apiService = context.read<ApiService>();
      final loadedExercises = await apiService.getExercises(widget.subject);
      setState(() {
        exercises = loadedExercises;
        isLoading = false;
      });
    } catch (e) {
      setState(() {
        error = e.toString();
        isLoading = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(widget.subject),
        centerTitle: true,
        elevation: 0,
      ),
      body: isLoading
          ? const Center(child: CircularProgressIndicator())
          : error != null
              ? Center(child: Text('Error: $error'))
              : ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: exercises.length,
                  itemBuilder: (context, index) {
                    return Padding(
                      padding: const EdgeInsets.only(bottom: 16),
                      child: ExerciseCard(exercise: exercises[index])
                          .animate()
                          .fadeIn(delay: Duration(milliseconds: index * 100))
                          .slideY(begin: 0.2),
                    );
                  },
                ),
    );
  }
}