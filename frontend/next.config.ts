import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
  // Produit un serveur autonome léger pour l'image Docker.
  output: "standalone",
};

export default nextConfig;
