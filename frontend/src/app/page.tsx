import StatutApi from "@/components/StatutApi";

const ONGLETS = ["Discuter", "Mon dossier", "Échéances", "Documents"];

export default function Accueil() {
  return (
    <div className="app">
      <header className="entete">
        <div className="logo" aria-hidden>
          M
        </div>
        <div>
          <h1 style={{ fontSize: 20 }}>Mate</h1>
          <p style={{ fontSize: 13, opacity: 0.8 }}>
            Ton assistant pour étudier en France
          </p>
        </div>
      </header>

      <main className="contenu">
        <section className="carte">
          <h2>Bienvenue</h2>
          <p className="secondaire">
            Squelette du projet : les fonctionnalités arrivent aux prochains
            sprints.
          </p>
        </section>
        <section className="carte">
          <h2>État du service</h2>
          <StatutApi />
        </section>
      </main>

      <nav className="onglets" aria-label="Navigation principale">
        {ONGLETS.map((nom, i) => (
          <a key={nom} href="#" aria-current={i === 0 ? "page" : undefined}>
            {nom}
          </a>
        ))}
      </nav>
    </div>
  );
}
