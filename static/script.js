const profileBtn = document.getElementById("profileBtn");
const dropdown = document.getElementById("dropdown");

if(profileBtn){

    profileBtn.addEventListener("click",function(e){

        e.stopPropagation();

        if(dropdown.style.display==="block"){

            dropdown.style.display="none";

        }

        else{

            dropdown.style.display="block";

        }

    });

    document.addEventListener("click",function(){

        dropdown.style.display="none";

    });

}