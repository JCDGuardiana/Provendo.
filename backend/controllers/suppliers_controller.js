const suppliers = require("../models/supplier"); 

exports.suppliers = async (req, res) => {
  try{
    return res.render("purchasing/suppliers", {
      title: "suppliers"
    })
  }catch(error){
    console.log(error)
  }
}

exports.add_suppliers = async (req, res) => {
  const {supplier_name, contact_person, contact_email, contact_address, contact_number, category} = req.body;

  if(!supplier_name || !contact_person || !contact_email || !contact_address || !contact_number || !category){
    return res.status(400).json({message: "Please fill all the fields"}); 
  }

}