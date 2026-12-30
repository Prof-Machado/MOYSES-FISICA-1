%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.2 · Dipolo Num Campo Uniforme

%% Dados
theta = linspace(-pi, pi, 400);

%% Energia potencial do dipolo: U(theta) = -p E cos(theta)
U = -cos(theta);

%% Pontos de equilíbrio
U_estavel  = -1;  % theta = 0   (p paralelo a E)
U_instavel =  1;  % theta = +-pi (p antiparalelo a E)

%% Resultado
fprintf('torque em theta = 90 graus: p E sin = 1; U(0) = -1 (mínimo), U(pi) = +1 (máximo)\n');

%% Gráfico
figure;
plot(rad2deg(theta), U, 'Color', [0.059 0.102 0.141], 'LineWidth', 2.5);
hold on;
plot(0, U_estavel, 'o', 'MarkerFaceColor', [0.294 0.431 0.502], 'MarkerEdgeColor', [0.294 0.431 0.502], 'MarkerSize', 9);
text(5, -0.95, 'estável (p || E)', 'Color', [0.294 0.431 0.502]);
plot([-180 180], [U_instavel U_instavel], 'o', 'MarkerFaceColor', [0.878 0.478 0.122], 'MarkerEdgeColor', [0.878 0.478 0.122], 'MarkerSize', 9);
text(-170, 0.85, 'instável (p antiparalelo)', 'Color', [0.878 0.478 0.122]);
xlabel('\theta (graus)'); ylabel('U / pE'); grid on; legend('U = -pE cos\theta', 'Location', 'north');
