import { campaignDetailsService, changeEndDateService, changeStatusService, createCampaignService, leadGeneratedService, updateCampaignService, viewCampaignLeadsService,viewCampaignListService } from "./campaign.service.js";

export const createCampaign = async (req, res) => {
  try {
    const {
      campaignName,
      campaignType,
      source,
      budget,
      startDate,
      endDate,
      descriptions,
    } = req.body;
    const { clientId } = req.params;

    const result = await createCampaignService({
      clientId,
      campaignName,
      campaignType,
      source,
      budget,
      startDate,
      endDate,
      descriptions,
    });
    return res.status(result.statusCode).json(result);
  } catch (error) {
    console.error("Create campaign error:", error);

    return res.status(500).json({
      success: false,
      message: "Internal server Error ",
    });
  }
};

export const changeStatus = async (req, res) => {
  try {
    const { campaignId } = req.params;
    const { status } = req.body;

    const validStatuses = ["active", "inactive"];

    if (!validStatuses.includes(status)) {
      return res.status(400).json({
        success: false,
        message: "Invalid campaign status. Allowed values: active, inactive"
      });
    }
    
    const result = await changeStatusService(campaignId, status);
    return res.status(result.statusCode).json(result);
  } catch (error) {
    console.error("Change Status controller error:", error);

    return res.status(500).json({
      success: false,
      message: "Internal server error",
    });
  }
};

export const changeEndDate=async(req,res)=>{
   try {
    const { campaignId } = req.params;
    const { endDate } = req.body;
    const result = await changeEndDateService(campaignId, endDate);
    return res.status(result.statusCode).json(result);
  } catch (error) {
    console.error("Change end date controller error:", error);

    return res.status(500).json({
      success: false,
      message: "Internal server error",
    });
  }
};

export const updateCampaign=async (req,res)=>{
   try {
    const { campaignId } = req.params;
    const [result] = await updateCampaignService(campaignId);
    return res.status(result.statusCode).json(result);
  } catch (error) {
    console.error("Update campaign controller error:", error);

    return res.status(500).json({
      success: false,
      message: "Internal server error",
    });
  }
};

export const viewCampaignList=async (req,res)=>{
   try {
    const { userType,clientId } = req.user;
    const result = await viewCampaignListService(clientId, userType);
    return res.status(result.statusCode).json(result);
  } catch (error) {
    console.error("view campaign list controller error:", error);

    return res.status(500).json({
      success: false,
      message: "Internal server error",
    });
  }
};

export const campaignDetails=async(req,res)=>{
   try {
    const { campaignId } = req.params;
    const result = await campaignDetailsService(campaignId);
    return res.status(result.statusCode).json(result);
  } catch (error) {
    console.error("Campaign details controller error:", error);

    return res.status(500).json({
      success: false,
      message: "Internal server error",
    });
  }
};

export const viewCampaignLeads=async (req,res)=>{
   try {
    const { campaignId } = req.params;
    const result = await viewCampaignLeadsService(campaignId);
    return res.status(result.statusCode).json(result);
  } catch (error) {
    console.error("View campaign leads controller error:", error);

    return res.status(500).json({
      success: false,
      message: "Internal server error",
    });
  }
};

export const leadGenerated=async(req,res)=>{
  try{
    const {clientId}=req.user;
    const result=await leadGeneratedService(clientId);
    return res.status(result.statusCode).json(result);
  }catch(error){
    console.error("lead generated count controller error:",error);

    return res.status(500).json({
      success:false,
      message:"Internal server error"
    });
  }
};
