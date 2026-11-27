import { useState, useEffect} from "react";
import AccountBox from "../components/accountBox.jsx";
import StrategiesBox from "../components/strategiesBox.jsx";
import PositionsBox from "../components/positionsBox.jsx";
import "./App.css";

function App() {
    const [openBox, setOpenBox] = useState(null);
    const [positions, setPositions] = useState([]);

    useEffect(() => {
        async function getPositions() {
            try {
                const response = await fetch("http://127.0.0.1:8000/positions");

                if (!response.ok) {
                    throw new Error("Could not get positions");
                }

                const data = await response.json();

                setPositions(data);
            } catch (error) {
                console.log(error)
            }
        }
        getPositions();
    }, []);

    function closeBox() {
        setOpenBox(null);
    }

    return (
        <main className="dashboard">
            <header className="dashboard-header">
                <h1>Trader HQ</h1>
            </header>

            <section className="dashboard-grid">
                <AccountBox onOpen={() => setOpenBox("account")} />
                <StrategiesBox onOpen={() => setOpenBox("strategy")} />
                <PositionsBox positions={positions} onOpen={() => setOpenBox("positions")} />
            </section>


            {openBox && (
                <div className="modal-overlay" onClick={closeBox}>
                    <section
                        className="expanded-box"

                        onClick={(event) => event.stopPropagation()}
                    >
                        <div className="expanded-box-header">
                            <h2>{openBox}</h2>

                            <button className="close-button" onClick={closeBox} aria-label="Close">
                                x
                            </button>
                        </div>

                        <div className="expanded-box-content"></div>
                    </section>
                </div>
            )}
        </main>
    );
}

export default App;

