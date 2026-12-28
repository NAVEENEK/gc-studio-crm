class LeadGeneratedModel {
  final int campaignId;
  final String campaignName;
  final int leadCount;

  LeadGeneratedModel({
    required this.campaignId,
    required this.campaignName,
    required this.leadCount
  });

  factory LeadGeneratedModel.fromJson(Map<String,dynamic> json){
    return LeadGeneratedModel(
      campaignId: (json['campaign_id']as num).toInt(), 
      campaignName: json['campaign_name'], 
      leadCount: (json['lead_count']as num).toInt()
      );
  }
}