import 'package:flutter/material.dart';
import 'package:frontend/core/theme/status_colors.dart';
import 'package:frontend/features/leads/provider/lead_status_provider.dart';
import 'package:frontend/shared/widgets/charts/app_pie_chart.dart';
import 'package:frontend/shared/widgets/charts/chart_data.dart';
import 'package:frontend/shared/widgets/empty_state.dart';
import 'package:frontend/shared/widgets/error_state.dart';
import 'package:provider/provider.dart';

class LeadStatusChart extends StatelessWidget {
  const LeadStatusChart({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      height: 350,
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(20),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            "Lead Status Overview",
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),

          const SizedBox(height: 20),

          Consumer<LeadStatusProvider>(
            builder: (context, provider, child) {
              // Loading state
              if (provider.isLoading) {
                return const Center(child: CircularProgressIndicator());
              }

              // Error state
              if (provider.errorMessage != null) {
                return ErrorState(
                  title: "Somethig Went wrong",
                  errorMessage: "Unable to load chart",
                );
              }

              if (provider.leadStatus.isEmpty) {
                return EmptyState(
                  title: "No Leads",
                  message: "No lead assigned to you",
                );
              }

              // Main content
              final chartData=provider.leadStatus.map((status){
                return ChartData(
                  label: status.status, 
                  count: status.count, 
                  color: StatusColors.getColor(status.status)
                  );
              }).toList();

              return Expanded(child: AppPieChart(data: chartData));
            },
          ),
        ],
      ),
    );
  }
}
