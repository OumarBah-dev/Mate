"use client";

import { useEffect, useState } from "react";

type Etat = "chargement" | "ok" | "ko";

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

/** Affiche si l'API FastAPI répond sur /health. */
export default function StatutApi() {
  const [etat, setEtat] = useState<Etat>("chargement");

  useEffect(() => {
    fetch(`${API_URL}/health`)
      .then((r) => setEtat(r.ok ? "ok" : "ko"))
      .catch(() => setEtat("ko"));
  }, []);

  const libelle = {
    chargement: "Vérification de l'API…",
    ok: "API connectée",
    ko: "API injoignable",
  }[etat];

  return (
    <span className="statut">
      <span className={`pastille ${etat === "chargement" ? "" : etat}`} />
      {libelle}
    </span>
  );
}
