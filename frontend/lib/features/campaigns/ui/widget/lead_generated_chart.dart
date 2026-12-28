import 'package:flutter/material.dart';
import 'package:frontend/features/campaigns/provider/lead_generated_provider.dart';
import 'package:frontend/shared/widgets/charts/app_pie_chart.dart';
import 'package:frontend/shared/widgets/charts/chart_colors.dart';
import 'package:frontend/shared/widgets/charts/chart_data.dart';
import 'package:frontend/shared/widgets/empty_state.dart';
import 'package:frontend/shared/widgets/error_state.dart';
import 'package:provider/provider.dart';

class LeadGeneratedChart extends StatelessWidget {
  const LeadGeneratedChart({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      height: 350,
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(20)
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            "Lead Generated Chart",
            style: TextStyle(fontSize: 18,fontWeight: FontWeight.bold,)
          ),

          const SizedBox(height: 20,),

           Consumer<LeadGeneratedProvider>(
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

              if (provider.campaignLeadCount.isEmpty) {
                return EmptyState(
                  title: "No Leads",
                  message: "No leads generated",
                );
              }

              // Main content
              final chartData=provider.campaignLeadCount.asMap().entries.map((entry){
                final index=entry.key;
                final Campaign=entry.value;

                return ChartData(
                  label: Campaign.campaignName, 
                  count: Campaign.leadCount, 
                  color: ChartColors.getColor(index)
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

        