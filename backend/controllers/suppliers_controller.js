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

  if(!/^[a-zA-Z\s]+$/.test(contact_email)){
    return res.status(400).json({message: "Please enter a valid email address"});
  }

  try{
    const newSupplier = new suppliers({
      supplier_name,
      contact_person,
      contact_email,
      contact_address,
      contact_number,
      category
    }); 
    await newSupplier.save();
    return res.status(200).json({message: "Supplier added successfully"});

    const data = await res.json(); 

    if(data.ok){
      return res.redirect("/purchasing/suppliers");
    }else{
      return res.status(400).json({message: "Failed to add supplier"});
    }

  } catch(error){
    
  }

}

exports.list_suppliers = async (req, res) => {

}


exports.update_suppliers = async (req, res) => {

}


exports.delete_suppliers = async (req, res) => {
  
}