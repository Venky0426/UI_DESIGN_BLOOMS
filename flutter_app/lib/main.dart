import 'package:flutter/material.dart';
import 'screens/home_screen.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: "Bloom's Taxonomy Generator",
      debugShowCheckedModeBanner: false,
      theme: ThemeData.dark(), // Inherits the dark theme from HomeScreen
      home: const HomeScreen(),
    );
  }
}
