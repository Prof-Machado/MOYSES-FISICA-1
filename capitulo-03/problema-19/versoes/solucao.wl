(* Problema 3.19 -- Velocidade Devida A Terra *)

(* Dados *)
g = 9.8;
nomes = {"Rotacao (Belem)", "Translacao"};
raios = {6.378*^6 Cos[1.46 Degree], 1.496*^11};
periodos = {86164.0, 3.156*^7};

(* Calculo e Resultado *)
Do[
  v = 2 Pi raios[[k]]/periodos[[k]];
  a = v^2/raios[[k]];
  Print[nomes[[k]], ": v = ", NumberForm[v, 4], " m/s, a = ",
    ScientificForm[a, 3], " m/s^2 = ", NumberForm[100 a/g, {4, 3}], " % de g"],
  {k, Length[raios]}
]
