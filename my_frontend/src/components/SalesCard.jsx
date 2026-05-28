import { THEME } from "../theme";

function SalesCard({ item }) {
  return (
    <div
      style={{
        border: `1px solid ${THEME.border.main}`,
        margin: "10px",
        padding: "16px",
        borderRadius: THEME.radius.md,
        background: THEME.background.primary,
        boxShadow: THEME.shadow.md,
        transition: THEME.transition.base,
        cursor: "pointer",
      }}
      onMouseOver={(e) => {
        e.currentTarget.style.boxShadow = THEME.shadow.primary;
        e.currentTarget.style.transform = "translateY(-2px)";
      }}
      onMouseOut={(e) => {
        e.currentTarget.style.boxShadow = THEME.shadow.md;
        e.currentTarget.style.transform = "translateY(0)";
      }}
    >
      <h3
        style={{
          margin: "0 0 10px 0",
          color: THEME.primary.main,
          fontWeight: "600",
        }}
      >
        {item.product_name}
      </h3>
      <p
        style={{
          margin: "6px 0",
          color: THEME.text.secondary,
          fontSize: "14px",
        }}
      >
        Sales:{" "}
        <strong style={{ color: THEME.success }}>
          ${parseFloat(item.sales).toFixed(2)}
        </strong>
      </p>
      <p
        style={{
          margin: "6px 0",
          color: THEME.text.secondary,
          fontSize: "14px",
        }}
      >
        Category: <strong>{item.category}</strong>
      </p>
      <p
        style={{
          margin: "6px 0",
          color: THEME.text.secondary,
          fontSize: "14px",
        }}
      >
        Region: <strong>{item.region}</strong>
      </p>
    </div>
  );
}

export default SalesCard;
