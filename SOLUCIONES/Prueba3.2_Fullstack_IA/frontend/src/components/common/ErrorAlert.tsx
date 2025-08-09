import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { TriangleAlert } from "lucide-react";

// Alerta de error reutilizable
const ErrorAlert = ({ title = "Error", message }: { title?: string; message: string }) => {
  if (!message) return null;
  return (
    <Alert variant="destructive" className="my-4">
      <TriangleAlert className="h-4 w-4" />
      <AlertTitle>{title}</AlertTitle>
      <AlertDescription>{message}</AlertDescription>
    </Alert>
  );
};

export default ErrorAlert;
