import db from "../config/db.js";

const checkStatus=async (req,res,next)=>{
  try{
    const {employeeId,userId,userType}=req.user;
    console.log("REQ.USER:", req.user);
console.log("USER TYPE:", userType);
    let query;
    let params;
    
    if(userType==="employee"){

      query=`SELECT employee_status AS status
                FROM employees
                WHERE employee_id = ?`;
      params=[employeeId];
    }else if(userType==="agency"){
      query=
        `select user_status as status 
        from agency_users
        where user_id=?`;
        params=[userId];
    }else{
      return res.status(401).json({
        message:"Invalid user type "
      });
    }

    const [result]= await db.query(query,params);

    if(result.length===0){
      return res.status(404).json({
        message:"User not found"
      });
    }
    if(result[0].status !== "active"){
      return res.status(403).json({
        message:"Your account is inactive"
      });
    }
    next();
  }catch(error){
    next(error);
  }
};
export default checkStatus;