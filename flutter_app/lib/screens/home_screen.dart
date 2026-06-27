import 'package:flutter/material.dart';
import '../models/conversion_model.dart';
import '../services/api_service.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final ApiService _apiService = ApiService();
  
  final TextEditingController _questionController = TextEditingController();
  final TextEditingController _wordCountController = TextEditingController(text: '20');
  
  String _targetLevel = 'L6';
  final List<String> _levels = ['L1', 'L2', 'L3', 'L4', 'L5', 'L6'];
  
  bool _isLoading = false;
  ConversionResponse? _response;
  String? _errorMessage;

  // The mockup colors
  final Color bgColor = const Color(0xFF0F111A);
  final Color cardColor = const Color(0xFF1A1C29);
  final Color inputColor = const Color(0xFF222536);
  final Color primaryPurple = const Color(0xFF6C63FF);
  final Color cyanAccent = const Color(0xFF00E5FF);

  Future<void> _convertQuestion() async {
    if (_questionController.text.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Please enter a question')),
      );
      return;
    }

    setState(() {
      _isLoading = true;
      _response = null;
      _errorMessage = null;
    });

    try {
      final request = ConversionRequest(
        question: _questionController.text,
        targetBloomLevel: _targetLevel,
        targetWordCount: int.tryParse(_wordCountController.text) ?? 20,
      );

      final response = await _apiService.convertQuestion(request);
      setState(() {
        _response = response;
      });
    } catch (e) {
      setState(() {
        _errorMessage = e.toString();
      });
    } finally {
      setState(() {
        _isLoading = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Theme(
      data: ThemeData.dark().copyWith(
        scaffoldBackgroundColor: bgColor,
        appBarTheme: AppBarTheme(
          backgroundColor: bgColor,
          elevation: 0,
        ),
      ),
      child: Scaffold(
        appBar: AppBar(
          title: Text(
            "Bloom's Generator",
            style: TextStyle(
              color: primaryPurple,
              fontWeight: FontWeight.bold,
              fontSize: 22,
            ),
          ),
          actions: [
            TextButton.icon(
              onPressed: () {},
              icon: Icon(Icons.menu_book, color: primaryPurple.withOpacity(0.8)),
              label: Text(
                'Case Studies',
                style: TextStyle(color: primaryPurple.withOpacity(0.8)),
              ),
            ),
          ],
        ),
        body: SingleChildScrollView(
          padding: const EdgeInsets.all(16.0),
          child: Column(
            children: [
              // TOP CARD: INPUTS
              Container(
                decoration: BoxDecoration(
                  color: cardColor,
                  borderRadius: BorderRadius.circular(24),
                ),
                padding: const EdgeInsets.all(20),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    // Question Input
                    Container(
                      decoration: BoxDecoration(
                        color: inputColor,
                        borderRadius: BorderRadius.circular(16),
                      ),
                      child: TextField(
                        controller: _questionController,
                        maxLines: 4,
                        style: const TextStyle(color: Colors.white, fontSize: 16),
                        decoration: const InputDecoration(
                          hintText: 'Explain how Quick Sort works.',
                          hintStyle: TextStyle(color: Colors.white54),
                          border: InputBorder.none,
                          contentPadding: EdgeInsets.all(16),
                        ),
                      ),
                    ),
                    const SizedBox(height: 20),
                    
                    // Dropdown and Word Count row
                    Row(
                      children: [
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                'Target Level',
                                style: TextStyle(color: primaryPurple, fontSize: 12, fontWeight: FontWeight.bold),
                              ),
                              const SizedBox(height: 8),
                              Container(
                                padding: const EdgeInsets.symmetric(horizontal: 16),
                                decoration: BoxDecoration(
                                  color: inputColor,
                                  borderRadius: BorderRadius.circular(12),
                                ),
                                child: DropdownButtonHideUnderline(
                                  child: DropdownButton<String>(
                                    value: _targetLevel,
                                    isExpanded: true,
                                    dropdownColor: inputColor,
                                    icon: const Icon(Icons.arrow_drop_down, color: Colors.white54),
                                    items: _levels.map((level) {
                                      return DropdownMenuItem(
                                        value: level,
                                        child: Text(level, style: const TextStyle(color: Colors.white)),
                                      );
                                    }).toList(),
                                    onChanged: (val) {
                                      setState(() {
                                        if (val != null) _targetLevel = val;
                                      });
                                    },
                                  ),
                                ),
                              ),
                            ],
                          ),
                        ),
                        const SizedBox(width: 16),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const Text(
                                'Word Count',
                                style: TextStyle(color: Colors.white70, fontSize: 12, fontWeight: FontWeight.bold),
                              ),
                              const SizedBox(height: 8),
                              Container(
                                padding: const EdgeInsets.symmetric(horizontal: 16),
                                decoration: BoxDecoration(
                                  color: inputColor,
                                  borderRadius: BorderRadius.circular(12),
                                ),
                                child: TextField(
                                  controller: _wordCountController,
                                  keyboardType: TextInputType.number,
                                  style: const TextStyle(color: Colors.white),
                                  decoration: const InputDecoration(
                                    border: InputBorder.none,
                                  ),
                                ),
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 24),
                    
                    // Generate Button
                    ElevatedButton.icon(
                      onPressed: _isLoading ? null : _convertQuestion,
                      icon: _isLoading 
                          ? const SizedBox(width: 20, height: 20, child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2))
                          : const Icon(Icons.auto_awesome, color: Colors.white),
                      label: Text(
                        _isLoading ? 'Generating...' : 'Generate',
                        style: const TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.bold),
                      ),
                      style: ElevatedButton.styleFrom(
                        backgroundColor: primaryPurple,
                        padding: const EdgeInsets.symmetric(vertical: 16),
                        shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(16),
                        ),
                        elevation: 0,
                      ),
                    ),
                  ],
                ),
              ),
              
              const SizedBox(height: 24),
              
              // Error Message
              if (_errorMessage != null)
                Container(
                  padding: const EdgeInsets.all(16),
                  margin: const EdgeInsets.only(bottom: 24),
                  decoration: BoxDecoration(
                    color: Colors.red.withOpacity(0.1),
                    borderRadius: BorderRadius.circular(16),
                    border: Border.all(color: Colors.red.withOpacity(0.3)),
                  ),
                  child: Text(
                    _errorMessage!,
                    style: const TextStyle(color: Colors.redAccent),
                  ),
                ),

              // RESULTS CARD
              if (_response != null)
                Container(
                  decoration: BoxDecoration(
                    color: cardColor,
                    borderRadius: BorderRadius.circular(24),
                    border: Border.all(color: primaryPurple.withOpacity(0.2)),
                  ),
                  padding: const EdgeInsets.all(24),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Analysis & Validation',
                        style: TextStyle(
                          color: cyanAccent,
                          fontSize: 22,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                      const SizedBox(height: 16),
                      _buildAnalysisRow('Detected Level', '${_response!.originalBloomLevel} (Conf: ${(_response!.confidence * 100).toStringAsFixed(1)}%)'),
                      _buildAnalysisRow('Detected Verb', _response!.detectedActionVerb),
                      _buildAnalysisRow('Topic', _response!.semanticTopic.length > 40 ? _response!.semanticTopic.substring(0, 40) + '...' : _response!.semanticTopic),
                      _buildAnalysisRow('Word Count', '${_response!.finalQuestion.split(' ').length} (Target: ${_response!.targetWordCount})'),
                      _buildAnalysisRow('Grammar Check', _response!.grammarStatus),
                      _buildAnalysisRow('Final Validation', _response!.validationStatus),
                      
                      const Padding(
                        padding: EdgeInsets.symmetric(vertical: 20),
                        child: Divider(color: Colors.white12, thickness: 1),
                      ),
                      
                      Text(
                        'Generated Question',
                        style: TextStyle(
                          color: primaryPurple,
                          fontSize: 20,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                      const SizedBox(height: 16),
                      Container(
                        width: double.infinity,
                        padding: const EdgeInsets.all(20),
                        decoration: BoxDecoration(
                          color: inputColor,
                          borderRadius: BorderRadius.circular(16),
                        ),
                        child: Text(
                          _response!.finalQuestion,
                          style: const TextStyle(
                            color: Colors.white,
                            fontSize: 16,
                            height: 1.5,
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildAnalysisRow(String label, String value) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          SizedBox(
            width: 120,
            child: Text(
              label,
              style: const TextStyle(
                color: Colors.white70,
                fontSize: 15,
                fontWeight: FontWeight.w500,
              ),
            ),
          ),
          Expanded(
            child: Text(
              value,
              style: const TextStyle(
                color: Colors.white,
                fontSize: 15,
              ),
            ),
          ),
        ],
      ),
    );
  }
}
