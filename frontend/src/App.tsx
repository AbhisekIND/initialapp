import Dashboard from "./components/Dashboard";

const App = () => {
  return (
    <div className="container">
      <div className="header">
        <div>
          <h1>Long-Term Equity Analyzer</h1>
          <p>Indian equities portfolio analysis for 3-10 year horizons.</p>
        </div>
        <div className="badge buy">Rule-based Recommendation: Buy</div>
      </div>
      <Dashboard />
      <p className="disclaimer">
        Disclaimer: This tool provides educational analysis based on public financial data and
        deterministic rules. It is not financial advice.
      </p>
    </div>
  );
};

export default App;
