type StockCardProps = {
  name: string;
  ticker: string;
  sector: string;
  score: number;
  recommendation: "Buy" | "Hold" | "Sell";
};

const StockCard = ({ name, ticker, sector, score, recommendation }: StockCardProps) => {
  const badgeClass =
    recommendation === "Buy" ? "badge buy" : recommendation === "Hold" ? "badge hold" : "badge sell";

  return (
    <div className="card" style={{ padding: 16 }}>
      <h3 style={{ margin: "0 0 8px" }}>{name}</h3>
      <p style={{ margin: "0 0 8px", color: "#475569" }}>{ticker} · {sector}</p>
      <div className={badgeClass}>{recommendation}</div>
      <p style={{ marginTop: 12 }}>Score: {score}/100</p>
    </div>
  );
};

export default StockCard;
