(* Problema 1.5 - Graos de areia e atomos num grao *)

(* Dados *)
praia = {4000, 100, 3};   (* m, comprimento x largura x profundidade *)
d = 0.5*^-3;               (* m, diametro de um grao *)
densidade = 2650;          (* kg/m^3, massa especifica da silica *)
massaMolar = 60;           (* g/mol, SiO2 *)
na = 6.02*^23;              (* 1/mol, Avogadro *)

(* Calculo: (a) graos na praia *)
v = Times @@ praia;             (* m^3 de areia *)
vg = Pi * d^3 / 6;               (* m^3, volume de um grao *)
ng = 0.6 * v / vg;                (* fracao de empacotamento 60% *)

(* Calculo: (b) atomos num grao *)
m = densidade * vg * 1000;        (* g, massa de um grao *)
nAtomos = 3 * m / massaMolar * na; (* 3 atomos por molecula de SiO2 *)

(* Resultado *)
Print["(a) graos na praia  N_g = ", ScientificForm[N[ng], 2]];
Print["(b) atomos num grao N_a = ", ScientificForm[N[nAtomos], 2]];
Print["N_a / N_g = ", Round[N[nAtomos / ng]]];
