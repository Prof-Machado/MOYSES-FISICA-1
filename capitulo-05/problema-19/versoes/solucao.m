%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.19
%  Bolinha Presa A Dois Fios

%% Dados
m = 1.0; g = 9.8; l = 1.0;

%% Tensões em função de omega
T1 = @(w) m * g / 2 + 3 * m * w.^2 * l / 8;
T2 = @(w) sqrt(3) * m / 8 * (w.^2 * l - 4 * g);

omega_critico = 2 * sqrt(g / l);   % acima disso o fio inferior fica frouxo (T2 = 0)

%% Conferência por sistema linear em omega = 7 rad/s
w0 = 7;
A = [0.5, -sqrt(3)/2; sqrt(3)/2, 0.5];
b = [m * g; m * w0^2 * sqrt(3) * l / 4];
sol = A \ b;
t1_check = sol(1); t2_check = sol(2);

%% Resultado
fprintf('omega crítico = %.3f rad/s (l = 1 m)\n', omega_critico);
fprintf('conferência em omega = %.0f: T1 = %.3f N, T2 = %.3f N\n', w0, t1_check, t2_check);
