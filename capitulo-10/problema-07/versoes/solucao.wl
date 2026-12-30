(* Problema 10.7 - O Buraco Negro de Laplace *)

(* Dados *)
G = 6.67*10^-11;
rho = 5520.0;
c = 3.0*10^8;
Dsol = 1.392*10^9;

(* Cálculo *)
D = c*Sqrt[3/(2*Pi*G*rho)];

(* Resultado *)
Print["D = ", ScientificForm[N[D], 4], " m = ", N[D/Dsol, 3], " diâmetros solares"];
