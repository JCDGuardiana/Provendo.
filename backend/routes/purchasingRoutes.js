const express = require("express"); 
const router = express.Router(); 

const {suppliers, add_suppliers} = require("../controllers/suppliers_controller"); 

router.get("/suppliers", suppliers);


router.post("/add_suppliers", add_suppliers);


module.exports = router;