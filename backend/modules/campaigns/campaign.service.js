import db from "../../config/db.js";

export const createCampaignService = async (campaignData) => {
  const {
    clientId,
    campaignName,
    campaignType,
    source,
    budget,
    startDate,
    endDate,
    descriptions,
  } = campaignData;

  const [result] = await db.query(
    `insert into Campaign(
    client_id,
    campaign_name,
    campaign_type,
    source,
    budget,
    start_date,
    end_date,
    descriptions
    )
    values (?,?,?,?,?,?,?,?)`,
    [
      clientId,
      campaignName,
      campaignType,
      source,
      budget,
      startDate,
      endDate,
      descriptions,
    ],
  );
  return {
    success: true,
    statusCode: 200,
    message: "campaign created successfully",
    campaignId: result.insertId,
  };
};

export const changeStatusService = async (campaignId, status) => {
  const [result] = await db.query(
    `update campaign
    set campaign_status=?
    where campaign_id=?`,
    [status, campaignId],
  );
  if (result.affectedRows === 0) {
    return {
      success: false,
      statusCode: 500,
      message: "Failed to update status",
    };
  }

  return {
    success: true,
    statusCode: 200,
    message: "Campaign status updated",
  };
};

export const changeEndDateService = async (campaignId, endDate) => {
  const [result] = await db.query(
    `update campaign
    set end_date=?
    where campaign_id=?`,
    [endDate, campaignId],
  );
  if (result.affectedRows === 0) {
    return {
      success: false,
      statusCode: 500,
      message: "Failed to update end date",
    };
  }

  return {
    success: true,
    statusCode: 200,
    message: "Campaign end date updated",
  };
};

export const updateCampaignService = async (campaignData) => {
  const { campaignName, campaignType, source, budget, descriptions } =
    campaignData;

  const [result] = await db.query(
    `update campaign
    set campaign_name=?,
    campaign_type=?,
    source=?,
    budget=?,
    descriptions=?
    where campaign_id=?`[
      (campaignName, campaignType, source, budget, descriptions, campaignId)
    ],
  );
  if (result.affectedRows === 0) {
    return {
      success: false,
      statusCode: 500,
      message: "Failed to update ",
    };
  }

  return {
    success: true,
    statusCode: 200,
    message: "updated",
  };
};

export const viewCampaignListService = async (clientId, userType) => {
  let query;
  let value = [];

  if (userType === "employee") {
    query = `select *
    from campaign
    where client_id=?
    `;
    value = [clientId];
  } else if (userType === "agency") {
    query = `select c.*,
    cl.client_name,
    cl.business_type,
    cl.email,
    cl.phone_number
    from campaign as c 
    inner join clients as cl
    on c.client_id=cl.client_id
    where c.campaign_status='active'
    `;

    if (clientId) {
      query += `and c.client_id=?`;
      value.push(clientId);
    }
  } else {
    return {
      success: false,
      statusCode: 403,
      message: "Unautherised access",
    };
  }
  const [result] = await db.query(query, value);
  return {
    success: true,
    statusCode: 200,
    message: "Campaign fetched successfully",
    data: result,
  };
};

export const campaignDetailsService = async (campaignId) => {
  const [result] = await db.query(
    `select * from 
    campaign where campaign_id=?`,
    [campaignId],
  );
  if (result.length === 0) {
    return {
      success: false,
      statusCode: 404,
      message: "Campaign not found",
    };
  }

  return {
    success: true,
    statusCode: 200,
    data: result[0],
  };
};

export const viewCampaignLeadsService = async (campaignId) => {
  const [result] = await db.query(
    `select * from leads 
    where campaign_id=? `,
    [campaignId],
  );
  return {
    success: true,
    statusCode: 200,
    data:result,
  };
};

export const leadGeneratedService=async(
  clientId
)=>{
  console.log("Client ID received:", clientId);
  
  const [result]=await db.query(
    `select 
    c.campaign_id,
    c.campaign_name,
    count(l.lead_id) as lead_count
    from campaign c
    left join leads l 
    on c.campaign_id=l.campaign_id
    where c.client_id=?
    group by c.campaign_id,c.campaign_name
    order by lead_count desc`,
    [clientId]
  );

  return{
    success:true,
    statusCode:200,
    result:result
  }
}




