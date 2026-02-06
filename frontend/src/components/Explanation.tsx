const Explanation = () => {
  return (
    <div>
      <h2 className="section-title">AI Explanation (Explain-Only)</h2>
      <p>
        The rules engine assigns a score of 78/100, which maps to a Buy recommendation for long-term
        investors. Strong revenue and EPS CAGRs and ROIC support the Business Quality score. Debt levels
        remain conservative, and free cash flow has been positive in all five years, strengthening the
        Financial Strength score. Valuation looks fair compared with historical PE and sector P/FCF.
      </p>
      <p>
        Risks include exposure to macro credit cycles, regulatory changes, and potential margin pressure.
        This explanation does not override the rules engine and does not forecast returns or price targets.
      </p>
    </div>
  );
};

export default Explanation;
