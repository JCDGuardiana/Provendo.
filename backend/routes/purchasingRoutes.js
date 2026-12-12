const express = require("express"); 
const router = express.Router(); 

const {suppliers, add_suppliers, list_suppliers, update_suppliers, delete_suppliers} = require("../controllers/suppliers_controller"); 

router.get("/suppliers", suppliers);


router.post("/add_suppliers", add_suppliers);


router.get("/list_suppliers", list_suppliers);  

router.put("/update_suppliers", update_suppliers); 
router.delete("/delete_suppliers:id", delete_suppliers);

module.exports = router;