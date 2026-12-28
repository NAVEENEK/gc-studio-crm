import 'package:flutter/material.dart';
import 'package:frontend/core/network/api_exception.dart';
import 'package:frontend/features/campaigns/models/campaign_model.dart';
import 'package:frontend/features/campaigns/services/campaign_service.dart';


class CampaignProvider extends ChangeNotifier {
  final CampaignService _campaignService;

  CampaignProvider(this._campaignService);

  bool _isLoading =false;
  bool get isLoading => _isLoading;

  String? _errorMessage;
  String? get errorMessage => _errorMessage;

  List<CampaignModel> _myCampaign=[];
  List<CampaignModel> get myCampaign => _myCampaign;

  String? _searchText="";
  String? get searchText => _searchText;

  String? _selectedStatus;
  String? get selectedStatus => _selectedStatus;

  Future<void>loadMyCampaigns({
    String? search,
    String? status
  })async{
    _searchText=search ;
    _selectedStatus= status ;
    try{
      _isLoading=true;
      _errorMessage=null;
      notifyListeners();

      _myCampaign=await _campaignService.getMyCampaigns(
        status:_selectedStatus,
        campaignName:_searchText?.isEmpty ==true ? null : _searchText
      );
    }on ApiException catch(e){
      _errorMessage=e.message;
    }finally{
      _isLoading=false;
      notifyListeners();
    }
  }
  Future<void> clearFilters() async{
    _selectedStatus=null;
    _searchText="";
    _myCampaign=[];
    notifyListeners();
    await loadMyCampaigns();
  }
}