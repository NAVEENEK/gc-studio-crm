import 'package:flutter/material.dart';
import 'package:frontend/core/network/api_exception.dart';
import 'package:frontend/features/campaigns/models/lead_generated_model.dart';
import 'package:frontend/features/campaigns/services/campaign_service.dart';

class LeadGeneratedProvider extends ChangeNotifier{
  final CampaignService _campaignService;

  LeadGeneratedProvider(this._campaignService);

  List<LeadGeneratedModel> campaignLeadCount=[];

  bool _isLoading=false;
  bool get isLoading=>_isLoading;

  String? _errorMessage ;
  String? get errorMessage => _errorMessage;

  Future<void>fetchCampaignLeadCount() async{
    _isLoading=true;
    _errorMessage=null;
    notifyListeners();

    try{
      campaignLeadCount=await _campaignService.fetchCampaignLeadCount();
    } catch(e){
      debugPrint("error:$e");
      _errorMessage=e.toString();
    }finally{
      _isLoading=false;
      notifyListeners();
    }
  }
}