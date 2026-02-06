const RiskFlags = () => {
  const risks = [
    "Moderate exposure to corporate lending cycles",
    "Competitive pressure on net interest margins",
    "Regulatory changes in capital adequacy norms"
  ];

  return (
    <div>
      <h2 className="section-title">Risk Flags</h2>
      {risks.map((risk) => (
        <div key={risk} className="risk-flag">
          {risk}
        </div>
      ))}
    </div>
  );
};

export default RiskFlags;
