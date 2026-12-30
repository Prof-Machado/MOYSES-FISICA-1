%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.10 · O Creme De Leite Na Balança

%% Dados
g = 9.8; h = 0.75; t = 2.0;

%% Cálculo
v = sqrt(2 * g * h);
mdot = 200 / (t + v / g);
m = mdot * t;

%% Resultado
fprintf('v = %.3f m/s; vazão = %.2f g/s; creme = %.1f g\n', v, mdot, m);

%% Gráfico
tt = linspace(0, t, 200);
figure; hold on;
plot(tt, mdot * tt + mdot * v / g, 'Color', [0.06 0.10 0.14], 'LineWidth', 2.5, ...
    'DisplayName', 'leitura da balança');
plot(tt, mdot * tt, 'Color', [0.51 0.66 0.73], 'LineWidth', 2.5, ...
    'DisplayName', 'creme no recipiente');
fill([tt, fliplr(tt)], [mdot * tt, fliplr(mdot * tt + mdot * v / g)], ...
    [0.86 0.91 0.93], 'EdgeColor', 'none', 'HandleVisibility', 'off');
text(1.0, mdot + 8, 'força de frear o filete', 'Color', [0.29 0.43 0.50], 'FontSize', 9);
plot([t t], [m 200], 'o', 'Color', [0.88 0.48 0.12], 'HandleVisibility', 'off');
text(t - 0.05, 203, '200 g', 'HorizontalAlignment', 'right', 'Color', [0.88 0.48 0.12]);
text(t - 0.05, m - 14, sprintf('%.0f g', m), 'HorizontalAlignment', 'right', 'Color', [0.88 0.48 0.12]);
xlabel('t (s)'); ylabel('massa (g)'); ylim([0 220]);
grid on; legend('show', 'Location', 'northwest', 'FontSize', 9); hold off;
