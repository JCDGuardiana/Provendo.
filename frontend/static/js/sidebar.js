   const dropdown = document.querySelectorAll("#dropdown-menu > button"); 


   dropdown.forEach((button)=> {
      button.addEventListener('click', () =>{
         const sublinks = button.nextElementSibling;
         const arrow = button.querySelector(".arrow-icon")

         sublinks.classList.toggle("hidden"); 

         const isHidden = !sublinks.classList.contains("hidden")
         arrow.style.transform = isHidden ? "rotate(90deg)" : ("rotate(0deg)");
      })
   })

