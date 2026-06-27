import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/conversion_model.dart';

class ApiService {
  // Use 10.0.2.2 for Android Emulator, or 127.0.0.1 for iOS Simulator/Physical Device (with adb reverse)
  String baseUrl = "http://10.0.2.2:8000";

  void setBaseUrl(String url) {
    baseUrl = url;
  }

  Future<ConversionResponse> convertQuestion(ConversionRequest request) async {
    final url = Uri.parse('$baseUrl/api/convert');
    
    try {
      final response = await http.post(
        url,
        headers: {"Content-Type": "application/json"},
        body: jsonEncode(request.toJson()),
      ).timeout(const Duration(minutes: 5)); // 5 mins timeout because models are slow

      if (response.statusCode == 200) {
        return ConversionResponse.fromJson(jsonDecode(response.body));
      } else {
        throw Exception("Server Error: ${response.statusCode}\n${response.body}");
      }
    } catch (e) {
      throw Exception("Failed to connect: $e");
    }
  }
}
