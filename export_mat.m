function export_mat(src, out, pattern)
%EXPORT_MAT Flatten Mike's ImagerStruct .mat files into CSVs that capillary_co2.py reads.
%
%   export_mat()                 % defaults below: Qinwen's files (Qh_*.mat) -> data/export/
%   export_mat(SRC, OUT)
%   export_mat(SRC, OUT, PATTERNS)  % file name pattern(s), e.g. the other imagers' files:
%       export_mat(SRC, 'data/export_others', {'Baseline*.mat', 'Capillary*.mat', '*summary.mat'})
%
% The .mat files hold MATLAB tables (Vasometrics output), which scipy cannot read, so this step
% runs in MATLAB:  module load matlab/r2024b && matlab -batch "export_mat"
%
% Writes to OUT (default data/export/, git-ignored):
%   _mice.csv     one row per imaging session: imager, ImagerStruct.Mouse(ii).Metadata + vessel count
%   _meta.csv     one row per vessel: depth, artery/vein flags, ROI path, rows and Line columns
%   _cycles.csv   one row per z-stack (= one diameter timepoint): dataset (1 baseline, 2 CO2 or
%                 2nd baseline, 3 recovery), stack number, start/end time (s from the first frame
%                 of dataset 1), HR, RESP and per-stack CO2 (SensorMean/SensorMax, from ReadTables)
%   <file>__mNN__vKK.csv   ImagerStruct.Mouse(NN).Vessel(KK).VasometricExcel as is
%   CO2_<file>__mNN.csv    raw CO2 sensor log (t_s on the same clock as _cycles.csv; co2 raw,
%                          raw/1000 = %), only for sessions that have one
% <file> is the .mat name without extension, spaces replaced by '_'.
% Files from other imagers (Stella, Yingshan) have no ReadTables (no frame clock, no sensor log): their
% sessions get no _cycles.csv rows and no CO2 log; the Air/CO2 label per row is in the vessel CSV (Var1).

if nargin < 1
    src = '/gpfs/fs3/archive/dkell12_lab/BrainFlowZZZ/Mike_G/Capillary Diameter CO2/';
end
if nargin < 2
    out = fullfile(fileparts(mfilename('fullpath')), 'data', 'export');
end
if nargin < 3
    pattern = 'Qh_*.mat';
end
if ~exist(out, 'dir'), mkdir(out); end

f = cellfun(@(p) dir(fullfile(src, p)), cellstr(pattern), 'UniformOutput', false);
f = vertcat(f{:});
mice = {}; meta = {}; cyc = {};
for i = 1:numel(f)
    S = load(fullfile(src, f(i).name));
    M = S.ImagerStruct.Mouse;
    imager = string(S.ImagerStruct.NameOfImager);
    key = strrep(strrep(f(i).name, '.mat', ''), ' ', '_');
    fprintf('%s: %d sessions\n', f(i).name, numel(M));
    for ii = 1:numel(M)
        % --- session metadata
        md = M(ii).Metadata; fn = fieldnames(md);
        vals = cellfun(@(q) string(md.(q)), fn, 'UniformOutput', false);
        mice(end+1, :) = [{f(i).name, imager, ii, string(M(ii).Name), numel(M(ii).Vessel), ...
            string(M(ii).Path.Matlab)}, vals']; %#ok<AGROW>

        % --- vessels
        V = M(ii).Vessel;
        for kk = 1:numel(V)
            T = V(kk).VasometricExcel;
            nl = sum(startsWith(T.Properties.VariableNames, 'Line'));
            meta(end+1, :) = {f(i).name, ii, string(M(ii).Name), kk, V(kk).Name, string(V(kk).Path), ...
                V(kk).Artery, V(kk).ArteryOrder, V(kk).Vein, V(kk).VeinOrder, ...
                V(kk).UnknownVesselDetermination, V(kk).Depth, height(T), nl}; %#ok<AGROW>
            writetable(T, fullfile(out, sprintf('%s__m%02d__v%02d.csv', key, ii, kk)));
        end

        % --- per-stack timing and physiology
        m = M(ii).ReadTables.Matlab; t0 = [];
        if ~isstruct(m), continue; end  % no timing or sensor tables (other imagers)
        for k = 1:numel(m.TiffDataset)
            td = m.TiffDataset(k); tm = td.XML.timing;
            if isempty(t0), t0 = tm.clockTime(1); end
            sn = tm.stackNumber; r = m.result(k);
            for s = unique(sn(~isnan(sn)))'
                idx = sn == s; ct = tm.clockTime(idx);
                cyc(end+1, :) = {f(i).name, ii, string(M(ii).Name), k, string(td.folder), s, sum(idx), ...
                    seconds(ct(1) - t0), seconds(ct(end) - t0), td.XML.scan.framePeriod, ...
                    td.XML.imaging.pixelSizeX, td.XML.optics.zoom, ...
                    pick(r.HR, s), pick(r.RESP, s), pick(r.SensorMean, s), pick(r.SensorMax, s)}; %#ok<AGROW>
            end
        end

        % --- raw CO2 sensor log ("Only Baseline" sessions have none)
        s = m.SensorDataset_CO2;
        if isfield(s, 'TimeDateTime') && ~isempty(s.TimeDateTime)
            C = table(seconds(s.TimeDateTime - t0), s.CO2Signal, 'VariableNames', {'t_s', 'co2'});
            writetable(C, fullfile(out, sprintf('CO2_%s__m%02d.csv', key, ii)));
        end
    end
end

writetable(cell2table(mice, 'VariableNames', [{'file', 'imager', 'mouse_idx', 'mouse', 'nvessels', 'matpath'}, fn']), ...
    fullfile(out, '_mice.csv'));
writetable(cell2table(meta, 'VariableNames', {'file', 'mouse_idx', 'mouse', 'vessel_idx', 'vessel_name', ...
    'path', 'artery', 'artery_order', 'vein', 'vein_order', 'unknown', 'depth', 'nrows', 'nlines'}), ...
    fullfile(out, '_meta.csv'));
if isempty(cyc), cyc = cell(0, 16); end
writetable(cell2table(cyc, 'VariableNames', {'file', 'mouse_idx', 'mouse', 'dataset', 'folder', 'stack', ...
    'nframes', 't_start_s', 't_end_s', 'framePeriod', 'pixUm', 'zoom', 'HR', 'RESP', 'SensorMean', ...
    'SensorMax'}), fullfile(out, '_cycles.csv'));
fprintf('Wrote %s\n', out);
end

function y = pick(v, s)
% Physiology vectors are sometimes shorter than the stack count.
if s <= numel(v), y = v(s); else, y = NaN; end
end
