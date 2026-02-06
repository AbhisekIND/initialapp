const ScoreBreakdown = () => {
  const scores = [
    { label: "Business Quality", value: 32, max: 40 },
    { label: "Financial Strength", value: 22, max: 25 },
    { label: "Valuation", value: 18, max: 25 },
    { label: "Governance & Risk", value: 8, max: 10 }
  ];

  return (
    <div>
      <h2 className="section-title">Score Breakdown</h2>
      {scores.map((score) => (
        <div key={score.label} className="metric">
          <span>{score.label}</span>
          <strong>
            {score.value}/{score.max}
          </strong>
        </div>
      ))}
    </div>
  );
};

export default ScoreBreakdown;
