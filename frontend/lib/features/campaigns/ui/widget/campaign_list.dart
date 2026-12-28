import 'package:flutter/material.dart';
import 'package:frontend/core/routes/app_routes.dart';
import 'package:frontend/features/campaigns/provider/campaign_provider.dart';
import 'package:frontend/shared/widgets/empty_state.dart';
import 'package:frontend/shared/widgets/error_state.dart';
import 'package:frontend/shared/widgets/list_widget.dart';
import 'package:frontend/shared/widgets/status_indicator.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';
import 'package:intl/intl.dart';

class CampaignList extends StatelessWidget {
  const CampaignList({super.key});

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.white,
      borderRadius: BorderRadius.circular(18),
      elevation: 2,
      child: SizedBox(
        height: 280,
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Column(
            children: [
              //header
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    "Campaign",
                    style: const TextStyle(
                      fontSize: 17,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 16),

              Expanded(
                child: Consumer<CampaignProvider>(
                  builder: (context, Provider, child) {
                    if (Provider.isLoading) {
                      return const CircularProgressIndicator();
                    } else if (Provider.errorMessage != null) {
                      return ErrorState(
                        title: "Error",
                        errorMessage: Provider.errorMessage!,
                      );
                    } else if (Provider.myCampaign.isEmpty) {
                      return EmptyState(
                        title: "No Leads",
                        message: "No leads assigned to you",
                      );
                    }
                    return ListWidget(
                      items: Provider.myCampaign,
                      column: const [
                        "Campaign",
                        "Type",
                        "Source",
                        "End date ",
                        "Status",
                      ],
                      columnFlex: const [3, 5, 3, 2, 2],
                      rowBuilder: (campaign) {
                        return [
                          campaign.campaignName,
                          campaign.campaignType ?? "Not provided",
                          campaign.source ?? "No campaign",
                          campaign.endDate != null 
                          ?DateFormat("dd/MM/yyyy").format(campaign.endDate!)
                          :"Not provided",
                          StatusIndicator(status: campaign.status ?? "Unknown"),
                        ];
                      },
                      onTap: (Campaign) {
                        context.push(
                          AppRoutes.clientLeadInfo,
                          extra: Campaign.campaignId,
                        );
                      },
                    );
                  },
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
