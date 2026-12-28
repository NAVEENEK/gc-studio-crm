import express from "express";
import { verifyToken } from "../../middleware/verifyToken.js";
import { allowRole } from "../../middleware/allowRole.js";
import {
  createCampaign,
  changeStatus,
  changeEndDate,
  updateCampaign,
  viewCampaignList,
  campaignDetails,
  viewCampaignLeads,
  leadGenerated,
} from "./campaign.controller.js";
import checkStatus from "../../middleware/checkStatus.js";

const router = express.Router();

// Create new campaign (Agency admin/manager or Client manager)
router.post("/create/:clientId", verifyToken, allowRole("admin", "user"),checkStatus,createCampaign);

// Change campaign status
router.patch("/status/:campaignId", verifyToken, allowRole("admin", "user"),checkStatus, changeStatus);

// Change campaign end date
router.patch("/endDate/:campaignId", verifyToken, allowRole("admin", "user"),checkStatus, changeEndDate);

// Update general campaign details
router.patch("/update/:campaignId", verifyToken, allowRole("admin", "manager"),checkStatus, updateCampaign);

// View campaigns list / filters
router.get("/view", verifyToken,checkStatus, viewCampaignList);

// Campaign details by ID
router.get("/info/:campaignId", verifyToken,checkStatus,campaignDetails);

// View leads for a specific campaign
router.get("/leads/:campaignId", verifyToken, checkStatus,viewCampaignLeads);

//lead generated count
router.get("/count",verifyToken,checkStatus,leadGenerated);



export default router;

