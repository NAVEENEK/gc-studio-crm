import 'package:flutter/material.dart';
import 'package:frontend/features/campaigns/provider/campaign_provider.dart';
import 'package:frontend/features/campaigns/provider/lead_generated_provider.dart';
import 'package:frontend/features/campaigns/ui/widget/campaign_list.dart';
import 'package:frontend/features/campaigns/ui/widget/lead_generated_chart.dart';
import 'package:frontend/features/followups/ui/widget/upcoming_followups.dart';
import 'package:frontend/shared/widgets/performance_card.dart';
import 'package:frontend/shared/widgets/search_dropdown.dart';
import 'package:frontend/shared/widgets/search_section.dart';
import 'package:provider/provider.dart';

class Campaign extends StatefulWidget {
  const Campaign({super.key});

  @override
  State<Campaign> createState() => _CampaignState();
}

class _CampaignState extends State<Campaign> {
  final TextEditingController _searchController=TextEditingController();

  @override
  void initState(){
    super.initState();

    WidgetsBinding.instance.addPostFrameCallback((_){
      if(!mounted)return;

      context.read<CampaignProvider>().loadMyCampaigns();

      context.read<LeadGeneratedProvider>().fetchCampaignLeadCount();
    });
  }

  @override
  void dispose(){
    _searchController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final  campaignProvider=context.watch<CampaignProvider>();
    return SingleChildScrollView(
      child: Container(
        child: Column(
          children: [
            Column(
              children: [
                Text(
                  "Campaign",
                  style: const TextStyle(
                    color: Colors.black,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                const SizedBox(height: 16,),
                Text(
                  "Overview of all campaign and their performance",
                  style: TextStyle(
                    color: Colors.grey,
                    fontWeight: FontWeight.normal
                  ),
                )
              ], 
            ),
            const SizedBox(height: 10,),
            // performance card 
            Wrap(
              spacing: 16,
              runSpacing: 16,
              children: [
                PerformanceCard(
                  icon: Icons.people_alt_outlined, 
                  text: "Totol Campaign", 
                  color: Colors.blue
                  ),
                  PerformanceCard(
                    icon: Icons.table_restaurant_outlined, 
                    text: "Total Leads", 
                    color: const Color.fromARGB(255, 13, 65, 15)
                    ),
                    PerformanceCard(icon: Icons.high_quality_outlined, text: "Active Campaign", color: Colors.black),
                    PerformanceCard(icon: Icons.lock_clock_outlined, text: "Top Campaign", color: Colors.yellow),
                    
              ],
            ),
            
            

            const SizedBox(height: 10,),

            Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                //lead status chart
                Expanded(child: const LeadGeneratedChart()),
                const SizedBox(width: 5,),
                //upcomming follow up list 
                Expanded(child: const UpcomingFollowups()),
              ],
            ),
           const SizedBox(height: 10,),
            //seach bar
            SearchSection(
              hintText: "Search Campaign", 
              controller: _searchController,
              onChanged: (value){
                campaignProvider.loadMyCampaigns(search: value);
              },
              onClear: (){
                _searchController.clear();
                campaignProvider.clearFilters();
              },
              filters: [
                SearchDropdown(
                  hint: "Status", 
                  value: campaignProvider.selectedStatus, 
                  items: const[
                    DropdownMenuItem(
                      value: "Active",
                      child: Text("active"),
                      ),
                      DropdownMenuItem(
                      value: "Inactive",
                      child: Text("inactive"),
                      ),
                  ], 
                  onChanged: (value){
                    campaignProvider.loadMyCampaigns(status: value);
                  }
                  )
                
              ],
              ),
            const SizedBox(height: 10,),
            //lead list 
            CampaignList()  
          ],
        ),
      ),
    ) ;
  }
}