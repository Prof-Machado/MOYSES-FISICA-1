(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.9 *)
(* A Polia com Massa *)

(* Dados *)
m = 2.0; mp = 1.0; M = 1.0; g = 9.8;

(* Sistema linear nas incógnitas {a, T, T'} *)
(* m a = T' - T ; mp a = mp g - T' ; (M/2) a = T - T' *)
sol = Solve[{
   m a == Tp - T,
   mp a == mp g - Tp,
   (M/2) a == T - Tp
  }, {a, T, Tp}][[1]];
{aVal, TVal, TpVal} = {a, T, Tp} /. sol;

(* Fórmulas fechadas para conferência *)
aFormula = mp g/(m + mp + M/2);
TFormula = m mp g/(m + mp + M/2);
TpFormula = (m + M/2) mp g/(m + mp + M/2);

(* Resultado *)
Print["a = ", N[aVal, 5], " (fórmula ", N[aFormula, 5], ")"];
Print["T = ", N[TVal, 5], " (fórmula ", N[TFormula, 5], ")"];
Print["T' = ", N[TpVal, 5], " (fórmula ", N[TpFormula, 5], ")"];
