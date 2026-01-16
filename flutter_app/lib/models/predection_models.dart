class Subject {
  final String name;

  Subject({required this.name});

  factory Subject.fromJson(String json) {
    return Subject(name: json);
  }
}

class NotePrediction {
  final String subject;
  final double studyHours;
  final double predictedNote;
  final String performance;
  final String performanceIcon;
  final String color;
  final String recommendation;

  NotePrediction({
    required this.subject,
    required this.studyHours,
    required this.predictedNote,
    required this.performance,
    required this.performanceIcon,
    required this.color,
    required this.recommendation,
  });

  factory NotePrediction.fromJson(Map<String, dynamic> json) {
    return NotePrediction(
      subject: json['subject'],
      studyHours: json['study_hours'].toDouble(),
      predictedNote: json['predicted_note'].toDouble(),
      performance: json['performance'],
      performanceIcon: json['performance_icon'],
      color: json['color'],
      recommendation: json['recommendation'],
    );
  }
}

class Exercise {
  final int id;
  final String title;
  final String difficulty;
  final String description;
  final List<String> objectives;
  final String duration;

  Exercise({
    required this.id,
    required this.title,
    required this.difficulty,
    required this.description,
    required this.objectives,
    required this.duration,
  });

  factory Exercise.fromJson(Map<String, dynamic> json) {
    return Exercise(
      id: json['id'],
      title: json['title'],
      difficulty: json['difficulty'],
      description: json['description'],
      objectives: List<String>.from(json['objectives']),
      duration: json['duration'],
    );
  }
}

class HoursPrediction {
  final String subject;
  final double targetNote;
  final double predictedHours;
  final String studyTip;
  final Exercise? recommendedExercise;
  final List<Exercise> allExercises;

  HoursPrediction({
    required this.subject,
    required this.targetNote,
    required this.predictedHours,
    required this.studyTip,
    this.recommendedExercise,
    required this.allExercises,
  });

  factory HoursPrediction.fromJson(Map<String, dynamic> json) {
    return HoursPrediction(
      subject: json['subject'],
      targetNote: json['target_note'].toDouble(),
      predictedHours: json['predicted_hours'].toDouble(),
      studyTip: json['study_tip'],
      recommendedExercise: json['recommended_exercise'] != null
          ? Exercise.fromJson(json['recommended_exercise'])
          : null,
      allExercises: (json['all_exercises'] as List)
          .map((e) => Exercise.fromJson(e))
          .toList(),
    );
  }
}