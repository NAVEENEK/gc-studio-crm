import express from "express";
import { verifyToken } from "../../middleware/verifyToken.js";
import { allowRole } from "../../middleware/allowRole.js";
import {
  createCampaign,
  changeStatus,
  changeEndDate,
  updateCampaign,
  viewCampaigns,
  campaignDetails,
  viewCampaignLeads,
} from "./campaign.controller.js";
import checkStatus from "../../middleware/checkStatus.js";

const router = express.Router();

// Create new campaign (Agency admin/manager or Client manager)
router.post("/create", verifyToken, allowRole("admin", "user"),checkStatus,createCampaign);

// Change campaign status
router.patch("/status/:campaignId", verifyToken, allowRole("admin", "manager"),checkStatus, changeStatus);

// Change campaign end date
router.patch("/endDate/:campaignId", verifyToken, allowRole("admin", "manager"),checkStatus, changeEndDate);

// Update general campaign details
router.patch("/update/:campaignId", verifyToken, allowRole("admin", "manager"),checkStatus, updateCampaign);

// View campaigns list / filters
router.get("/view", verifyToken,checkStatus, viewCampaigns);

// Campaign details by ID
router.get("/info/:campaignId", verifyToken,checkStatus,campaignDetails);

// View leads for a specific campaign
router.get("/leads/:campaignId", verifyToken, checkStatus,viewCampaignLeads);



export default router;

