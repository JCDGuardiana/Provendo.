const form_modal = document.getElementById("form-modal");
const addbtn = document.getElementById("addbtn");
const closebtn = document.getElementById("add_suppliers");
const cancel = document.getElementById("cancel-btn");
const suppliers_name = document.getElementById("suppliers_name");
const contact_person = document.getElementById("contact_person")
const contact_email = document.getElementById("contact_email");
const contact_address = document.getElementById("contact_address"); 
const contact_number = document.getElementById("contact_number"); 
const category = document.getElementById("category")
const submit = document.getElementById("submit");



addbtn.addEventListener("click", () => {
  if(form_modal === null) return; 

  form_modal.classList.toggle("hidden")
})










closebtn.addEventListener("click", () => {
  clsbtn_and_cancelbtn();
})

cancel.addEventListener("click", () => {
  clsbtn_and_cancelbtn(); 
})


function clsbtn_and_cancelbtn(){
  form_modal.classList.add("hidden")
}
 

