import Explanation from "./Explanation";
import RiskFlags from "./RiskFlags";
import ScoreBreakdown from "./ScoreBreakdown";
import StockCard from "./StockCard";

const Dashboard = () => {
  return (
    <div className="grid">
      <div className="card" style={{ gridColumn: "span 2" }}>
        <h2 className="section-title">Portfolio Overview</h2>
        <p>Total Holdings: 5 | Sector Mix: IT 40%, Banking 30%, FMCG 30%</p>
        <div className="grid" style={{ marginTop: 16 }}>
          <StockCard
            name="HDFC Bank"
            ticker="HDFCBANK.NS"
            sector="Banking"
            score={78}
            recommendation="Buy"
          />
          <StockCard
            name="TCS"
            ticker="TCS.NS"
            sector="IT Services"
            score={70}
            recommendation="Hold"
          />
          <StockCard
            name="Hindustan Unilever"
            ticker="HINDUNILVR.NS"
            sector="FMCG"
            score={62}
            recommendation="Hold"
          />
        </div>
      </div>
      <div className="card">
        <ScoreBreakdown />
      </div>
      <div className="card">
        <RiskFlags />
      </div>
      <div className="card" style={{ gridColumn: "span 2" }}>
        <Explanation />
      </div>
    </div>
  );
};

export default Dashboard;
