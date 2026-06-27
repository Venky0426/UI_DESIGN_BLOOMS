class ConversionRequest {
  final String question;
  final String targetBloomLevel;
  final int targetWordCount;

  ConversionRequest({
    required this.question,
    required this.targetBloomLevel,
    required this.targetWordCount,
  });

  Map<String, dynamic> toJson() => {
        "question": question,
        "target_bloom_level": targetBloomLevel,
        "target_word_count": targetWordCount,
      };
}

class ConversionResponse {
  final String originalQuestion;
  final String originalBloomLevel;
  final String targetBloomLevel;
  final int targetWordCount;
  final String extractedSemantics;
  final String finalQuestion;
  final int attempts;
  final bool success;
  final String message;
  final double confidence;
  final String detectedActionVerb;
  final String semanticTopic;
  final String grammarStatus;
  final String validationStatus;

  ConversionResponse({
    required this.originalQuestion,
    required this.originalBloomLevel,
    required this.targetBloomLevel,
    required this.targetWordCount,
    required this.extractedSemantics,
    required this.finalQuestion,
    required this.attempts,
    required this.success,
    required this.message,
    this.confidence = 0.0,
    this.detectedActionVerb = '',
    this.semanticTopic = '',
    this.grammarStatus = '',
    this.validationStatus = '',
  });

  factory ConversionResponse.fromJson(Map<String, dynamic> json) =>
      ConversionResponse(
        originalQuestion: json["original_question"],
        originalBloomLevel: json["original_bloom_level"],
        targetBloomLevel: json["target_bloom_level"],
        targetWordCount: json["target_word_count"],
        extractedSemantics: json["extracted_semantics"],
        finalQuestion: json["final_question"],
        attempts: json["attempts"],
        success: json["success"],
        message: json["message"],
        confidence: json["confidence"]?.toDouble() ?? 0.0,
        detectedActionVerb: json["detected_action_verb"] ?? '',
        semanticTopic: json["semantic_topic"] ?? '',
        grammarStatus: json["grammar_status"] ?? '',
        validationStatus: json["validation_status"] ?? '',
      );
}
