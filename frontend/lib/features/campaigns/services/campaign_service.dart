
import 'dart:convert';

import 'package:dio/dio.dart';
import 'package:frontend/core/constants/api_endpoints.dart';
import 'package:frontend/core/network/api_service.dart';
import 'package:frontend/features/campaigns/models/campaign_model.dart';
import 'package:frontend/features/campaigns/models/lead_generated_model.dart';


class CampaignService {
  final ApiService _apiService;

  CampaignService(this._apiService);

  //fetch list of CampaignService
  Future<List<CampaignModel>> getMyCampaigns({
    String? status,
    String? campaignName
  })async{
    final response=await _apiService.get(
      path:ApiEndpoints.viewCampaigns,
    );
    final List<dynamic>data=response.data["data"];

    return data
    .map((json)=>CampaignModel.fromJson(json))
    .toList();
  }

  Future<List<LeadGeneratedModel>> fetchCampaignLeadCount()async{
    final response =await _apiService.get(
      path:ApiEndpoints.leadCounts
      );

      final List<dynamic>data =response.data['result'];

      return data.map((json)=> LeadGeneratedModel.fromJson(json)).toList();
  }
}