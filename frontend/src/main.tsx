import { QueryClient, QueryClientProvider, useQuery } from "@tanstack/react-query";
import axios from "axios";
import { createRoot } from "react-dom/client";

import "./style.css";

const queryClient = new QueryClient();

function App() {
  const health = useQuery({
    queryKey: ["api-health"],
    queryFn: async ({ signal }) => {
      const { data } = await axios.get<{ status: string }>("/api/health", {
        signal,
        timeout: 5000,
      });
      if (data.status !== "ok") {
        throw new Error("Respuesta de salud inesperada");
      }
      return data.status;
    },
    retry: false,
  });

  let status = "Comprobando la conexión con la API…";
  if (health.isSuccess) {
    status = "API disponible";
  }
  if (health.isError) {
    status = "No se pudo conectar con la API";
  }

  return (
    <main>
      <h1>Nocturna Shop</h1>
      <p role="status">{status}</p>
    </main>
  );
}

const root = document.getElementById("root");
if (!root) {
  throw new Error("Falta el elemento raíz");
}

createRoot(root).render(
  <QueryClientProvider client={queryClient}>
    <App />
  </QueryClientProvider>,
);
