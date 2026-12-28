import 'package:flutter/material.dart';
import 'package:frontend/core/network/api_service.dart';
import 'package:frontend/core/network/dio_client.dart';
import 'package:frontend/core/routes/app_router.dart';
import 'package:frontend/core/storage/storage_service.dart';
import 'package:frontend/features/auth/provider/auth_provider.dart';
import 'package:frontend/features/auth/service/auth_service.dart';
import 'package:frontend/features/campaigns/provider/campaign_provider.dart';
import 'package:frontend/features/campaigns/provider/lead_generated_provider.dart';
import 'package:frontend/features/campaigns/services/campaign_service.dart';
import 'package:frontend/features/followups/providers/follow_up_provider.dart';
import 'package:frontend/features/followups/services/follow_up_service.dart';
import 'package:frontend/features/leads/provider/lead_info_provider.dart';
import 'package:frontend/features/leads/provider/lead_provider.dart';
import 'package:frontend/features/leads/provider/lead_status_provider.dart';
import 'package:frontend/features/leads/services/lead_service.dart';
import 'package:frontend/features/notes/provider/note_provider.dart';
import 'package:frontend/features/notes/services/note_service.dart';
import 'package:provider/provider.dart';
import 'core/theme/app_theme.dart';

void main() {
  runApp(
    MultiProvider(
      providers: [
        //create a single StorageService object
        Provider<StorageService>(create: (_) => StorageService()),
        //create a single DioClient object
        Provider<DioClient>(
          create: (context) => DioClient(context.read<StorageService>()),
        ),
        //create a single ApiService object
        //and inject the existing DioClient
        Provider<ApiService>(
          create: (context) => ApiService(context.read<DioClient>()),
        ),
        //create a single AuthService object
        //and inject the existing ApiService
        Provider<AuthService>(
          create: (context) => AuthService(context.read<ApiService>()),
        ),
        //create a single AuthProvider object
        //and inject the existing AuthService
        ChangeNotifierProvider<AuthProvider>(
          create: (context) => AuthProvider(
            context.read<AuthService>(),
            context.read<StorageService>(),
          ),
        ),
        Provider<FollowUpService>(
          create: (context) => FollowUpService(context.read<ApiService>()),
        ),
        ChangeNotifierProvider<FollowUpProvider>(
          create: (context) =>
              FollowUpProvider(context.read<FollowUpService>()),
        ),
        Provider<LeadService>(
          create: (context) => LeadService(context.read<ApiService>()),
        ),
        ChangeNotifierProvider<LeadProvider>(
          create: (context) => LeadProvider(context.read<LeadService>()),
        ),
        ChangeNotifierProvider<LeadStatusProvider>(
          create: (context) => LeadStatusProvider(context.read<LeadService>()),
        ),
        ChangeNotifierProvider<LeadInfoProvider>(
          create: (context) => LeadInfoProvider(context.read<LeadService>()),
        ),
        Provider<NoteService>(
          create: (context) => NoteService(context.read<ApiService>()),
        ),
        ChangeNotifierProvider<NoteProvider>(
          create: (context) => NoteProvider(context.read<NoteService>()),
        ),
        Provider<CampaignService>(
          create: (context) => CampaignService(context.read<ApiService>()),
        ),
        ChangeNotifierProvider<CampaignProvider>(
          create: (context) =>
              CampaignProvider(context.read<CampaignService>()),
        ),
        ChangeNotifierProvider<LeadGeneratedProvider>(
          create: (context) =>
              LeadGeneratedProvider(context.read<CampaignService>()),
        ),
      ],
      child: const MyApp(),
    ),
  );
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp.router(
      debugShowCheckedModeBanner: false,
      theme: AppTheme.lightTheme,
      routerConfig: AppRouter.router,
    );
  }
}
