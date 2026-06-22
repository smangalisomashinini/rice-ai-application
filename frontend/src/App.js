import React, { useState } from "react";
import axios from "axios";


function App() {


  const [image, setImage] = useState(null);

  const [result, setResult] = useState("");

  const [label, setLabel] = useState("");

  const [loading, setLoading] = useState(false);



  const uploadImage = async () => {


    if (!image) {

      alert("Please select an image");

      return;

    }



    const formData = new FormData();


    formData.append(
      "file",
      image
    );



    try {


      setLoading(true);



      const response = await axios.post(

        "http://127.0.0.1:50000/upload",

        formData,

        {
          headers: {
            "Content-Type": "multipart/form-data"
          }
        }

      );



      setLabel(response.data.label);

      setResult(response.data.info);



    } catch (error) {


      console.log(error);

      alert(
        "Could not connect to backend"
      );


    } finally {


      setLoading(false);

    }


  };




  return (

    <div style={{
      padding:"40px",
      fontFamily:"Arial"
    }}>


      <h1>
        🌱 Rice Nutrient Detection AI
      </h1>



      <input

        type="file"

        accept="image/*"

        onChange={(e)=>
          setImage(e.target.files[0])
        }

      />



      <br/>
      <br/>



      <button

        onClick={uploadImage}

      >

        Analyze Rice Leaf

      </button>




      {

        loading &&

        <h3>
          Analyzing image...
        </h3>

      }




      {

        label &&

        <div>


          <h2>
            Detected:
          </h2>


          <p>
            {label}
          </p>


        </div>


      }





      {

        result &&

        <div>


          <h2>
            Recommendation:
          </h2>


          <p>
            {result}
          </p>


        </div>


      }



    </div>

  );

}



export default App;