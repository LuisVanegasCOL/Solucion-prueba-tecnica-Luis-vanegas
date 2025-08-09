import React, { useState } from "react";

interface PurchaseFormProps {
  onSubmit: (name: string, email: string) => Promise<void> | void;
  disabled?: boolean;
}

// Formulario de compra con validación básica
const PurchaseForm: React.FC<PurchaseFormProps> = ({ onSubmit, disabled }) => {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [errors, setErrors] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErrors(null);

    if (!name.trim()) return setErrors("El nombre es obligatorio.");
    const emailOk = /.+@.+\..+/.test(email);
    if (!emailOk) return setErrors("Email inválido.");

    await onSubmit(name.trim(), email.trim());
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-3">
      {errors && <p className="text-sm text-destructive">{errors}</p>}
      <div className="grid gap-2">
        <label className="text-sm" htmlFor="name">Nombre</label>
        <input
          id="name"
          value={name}
          onChange={(e) => setName(e.target.value)}
          className="px-3 py-2 rounded-md border bg-background"
          placeholder="Tu nombre"
          disabled={disabled}
        />
      </div>
      <div className="grid gap-2">
        <label className="text-sm" htmlFor="email">Email</label>
        <input
          id="email"
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          className="px-3 py-2 rounded-md border bg-background"
          placeholder="tucorreo@ejemplo.com"
          disabled={disabled}
        />
      </div>
      <button
        type="submit"
        disabled={disabled}
        className="w-full px-4 py-2 rounded-md bg-primary text-primary-foreground hover:opacity-90 disabled:opacity-60"
      >
        Confirmar compra
      </button>
    </form>
  );
};

export default PurchaseForm;
