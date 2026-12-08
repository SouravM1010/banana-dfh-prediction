  import { useEffect, useState } from "react";


  function App() {
    const [samples, setSamples] = useState([]);
    const [selectedSample, setSelectedSample] = useState("");
    const [prediction, setPrediction] = useState(null);
    const [genes, setGenes] = useState([]);
    const [validationData, setValidationData] = useState([]);
    const [page, setPage] = useState("dashboard");

    const thStyle = {
      border: "1px solid #ddd",
      padding: "12px",
      backgroundColor: "#f4f4f4",
      textAlign: "left"
    };

    const tdStyle = {
      border: "1px solid #ddd",
      padding: "10px"
    };

    const handlePredict = () => {
      console.log("Selected Sample:", selectedSample);

      fetch(`http://127.0.0.1:8000/predict/${selectedSample}`)
        .then((res) => res.json())
        .then((data) => {
          console.log("Prediction:", data);
          setPrediction(data);
        });
    };

    useEffect(() => {
      fetch("http://127.0.0.1:8000/genes")
        .then((res) => res.json())
        .then((data) => {
          setGenes(data);
        });

      fetch("http://127.0.0.1:8000/samples")
        .then((res) => res.json())
        .then((data) => {
          setSamples(data);
          if (data.length > 0) {
            setSelectedSample(data[0]);
          }
        });

      fetch("http://127.0.0.1:8000/validation")
        .then((res) => res.json())
        .then((data) => {
          setValidationData(data);
        });
    }, []);
   return(
    <div
      style={{
        maxWidth: "900px",
        margin: "0 auto",
        paddingTop: "0px",
        paddingLeft: "30px",
        paddingRight: "30px",
        paddingBottom: "30px",
        fontFamily: "Arial",
        transform: "translateY(5px)"
      }}
    >
      <h1>🍌 Banana DFH Prediction System</h1>
      <div style={{ marginBottom: "20px" }}>
        <button
          onClick={() => setPage("dashboard")}
          style={{ marginRight: "10px" }}
        >
          Dashboard
        </button>

        <button
          onClick={() => setPage("validation")}
        >
          Validation
        </button>
      </div>
      <button onClick={() => setPage("plots")}>
        Plots
      </button>

      {page === "dashboard" && (
        <>

          <p>
            Predict Days to Flowering (DFH) using genomic SNP markers
            and an RF + XGB ensemble model.
          </p>
          <div
            style={{
              display: "flex",
              gap: "15px",
              flexWrap: "wrap",
              marginTop: "20px",
              marginBottom: "25px",
              justifyContent: "center"
            }}
          >
            <div
              style={{
                border: "1px solid #ddd",
                borderRadius: "10px",
                padding: "15px",
                minWidth: "160px"
              }}
            >
              <h3>Samples</h3>
              <p>252</p>
            </div>

            <div
              style={{
                border: "1px solid #ddd",
                borderRadius: "10px",
                padding: "15px",
                minWidth: "160px"
              }}
            >
              <h3>Top SNPs</h3>
              <p>100</p>
            </div>

            <div
              style={{
                border: "1px solid #ddd",
                borderRadius: "10px",
                padding: "15px",
                minWidth: "160px"
              }}
            >
              <h3>R² Score</h3>
              <p>0.341</p>
            </div>

            <div
              style={{
                border: "1px solid #ddd",
                borderRadius: "10px",
                padding: "15px",
                minWidth: "160px"
              }}
            >
              <h3>RMSE</h3>
              <p>18.99 Days</p>
            </div>
          </div>

          <div style={{ marginTop: "20px" }}>
            <select
              value={selectedSample}
              onChange={(e) => setSelectedSample(e.target.value)}
              style={{
                padding: "10px",
                width: "250px",
                height: "38px"
              }}
            >
              {samples.map((sample) => (
                <option key={sample} value={sample}>
                  {sample}
                </option>
              ))}
            </select>

            <button
              onClick={handlePredict}
              style={{
                marginLeft: "10px",
                padding: "10px 20px",
                cursor: "pointer"
              }}
            >
              Predict
            </button>
          </div>

          {prediction && (
            <div
              style={{
                display: "flex",
                gap: "20px",
                marginTop: "30px",
                flexWrap: "wrap",
                justifyContent: "center"
              }}
            >
              <div
                style={{
                  border: "1px solid #ddd",
                  padding: "20px",
                  borderRadius: "10px",
                  minWidth: "200px"
                }}
              >
                <h3>Predicted DFH</h3>
                <p>{prediction.predicted_dfh} days</p>
              </div>

              <div
                style={{
                  border: "1px solid #ddd",
                  padding: "20px",
                  borderRadius: "10px",
                  minWidth: "200px"
                }}
              >
                <h3>Actual DFH</h3>
                <p>{prediction.actual_dfh} days</p>
              </div>

              <div
                style={{
                  border: "1px solid #ddd",
                  padding: "20px",
                  borderRadius: "10px",
                  minWidth: "200px"
                }}
              >
                <h3>Error</h3>
                <p>{prediction.error} days</p>
              </div>
            </div>
          )}

          <h2 style={{ marginTop: "40px" }}>
            🧬 Candidate Genes
          </h2>

          <div
            style={{
              display: "flex",
              flexWrap: "wrap",
              gap: "15px",
              justifyContent: "center"
            }}
          >
            <div
              style={{
                overflowX: "auto",
                marginTop: "20px"
              }}
            >
              <table
                style={{
                  width: "100%",
                  borderCollapse: "collapse",
                  background: "white"
                }}
              >
                <thead>
                  <tr>
                    <th style={thStyle}>SNP</th>
                    <th style={thStyle}>Mutation</th>
                    <th style={thStyle}>Gene</th>
                    <th style={thStyle}>Function</th>
                  </tr>
                </thead>

                <tbody>
                  {genes.slice(0, 13).map((gene, index) => (
                    <tr key={index}>
                      <td style={tdStyle}>{gene.SNP}</td>
                      <td style={tdStyle}>{gene.Mutation}</td>
                      <td style={tdStyle}>{gene.Nearest_Gene}</td>
                      <td style={tdStyle}>{gene.Gene_Function}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            
          </div>
        </>
      )
      }
      {
        page === "validation" && (
          <>
            <h2>📊 Model Validation</h2>

            <div
              style={{
                display: "flex",
                gap: "15px",
                flexWrap: "wrap",
                marginBottom: "25px"
              }}
            >

              <div
                style={{
                  border: "1px solid #ddd",
                  borderRadius: "10px",
                  padding: "15px",
                  minWidth: "160px"
                }}
              >
                <h3>R² Score</h3>
                <p>0.341</p>
              </div>

              <div
                style={{
                  border: "1px solid #ddd",
                  borderRadius: "10px",
                  padding: "15px",
                  minWidth: "160px"
                }}
              >
                <h3>RMSE</h3>
                <p>18.99 Days</p>
              </div>

              <div
                style={{
                  border: "1px solid #ddd",
                  borderRadius: "10px",
                  padding: "15px",
                  minWidth: "160px"
                }}
              >
                <h3>Samples</h3>
                <p>252</p>
              </div>
            </div>

            <h3>Actual vs Predicted Performance</h3>

            <table
              style={{
                width: "100%",
                borderCollapse: "collapse"
              }}
            >
              <table
                style={{
                  width: "100%",
                  borderCollapse: "collapse",
                  marginTop: "15px"
                }}
              ></table>

              <thead>
                <tr>
                  <th style={{ border: "1px solid #ddd", padding: "8px" }}>
                    Sample</th>
                  <th style={{ border: "1px solid #ddd", padding: "8px" }}>
                    Actual </th>
                  <th style={{ border: "1px solid #ddd", padding: "8px" }}>
                    Predicted</th>
                  <th style={{ border: "1px solid #ddd", padding: "8px" }}>
                    Error(Days)</th>
                </tr>
              </thead>

              <tbody>
                {validationData.map((row, index) => (
                  <tr key={index}>
                    <td style={{ border: "1px solid #ddd", padding: "8px" }}>
                      {row.Sample}
                    </td>

                    <td style={{ border: "1px solid #ddd", padding: "8px" }}>
                      {Number(row.Actual_DFH).toFixed(2)}
                    </td>

                    <td style={{ border: "1px solid #ddd", padding: "8px" }}>
                      {Number(row.Predicted_DFH).toFixed(2)}
                    </td>

                    <td
                      style={{
                        border: "1px solid #ddd",
                        padding: "8px",
                        color:
                          row.Error < 2
                            ? "lightgreen"
                            : row.Error < 4
                              ? "orange"
                              : "red"
                      }}
                    >
                      {Number(row.Error).toFixed(2)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </>
        )
      }

      {
        page === "plots" && (
          <div style={{ marginTop: "20px" }}>
            <h2>GWAS Analysis Plots</h2>

            <p>
              Total SNPs Tested: 27,904
            </p>

            <p>
              Genome-wide Significant SNPs: 7
            </p>

            <div style={{ marginTop: "30px" }}>
              <h3>Manhattan Plot</h3>

              <img
                src="/Publication_Manhattan.png"
                alt="Manhattan Plot"
                style={{
                  width: "100%",
                  maxWidth: "1000px",
                  border: "1px solid #ddd"
                }}
              />
            </div>

            <div style={{ marginTop: "40px" }}>
              <h3>QQ Plot</h3>

              <img
                src="/Publication_QQ_Plot.png"
                alt="QQ Plot"
                style={{
                  width: "100%",
                  maxWidth: "700px",
                  border: "1px solid #ddd"
                }}
              />
            </div>
          </div>
        )
      }

    </div >
   );
  }
  export default App;