import "../src/App.css";

function PositionsBox({ onOpen, positions }){
    return(
        <button className="dashboard-box" onClick={onOpen}>
            <div>
                <h2>Open Positions</h2>
            </div>

            <div>
                {positions.length === 0 ? (
                    <p>No open positions</p>
                ) : (
                    positions.map((position) => (
                        <div key={position.symbol}>
                            <p>{position.symbol}</p>
                            <p>Current price: ${position.current_price}</p>
                            <p>Quantity: {position.quantity}</p>
                            <p>P/L: ${position.unrealized_profit_loss}</p>
                        </div>
                    ))
                )}
            </div>
        </button>
    );
}

export default PositionsBox;