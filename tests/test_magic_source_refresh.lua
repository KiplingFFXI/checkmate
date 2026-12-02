-- Status resistance traits change which magic evasion applies to a monster.
local magic = require('core.magic');
local spells = require('data.spells');
local base = spells.MEVA_BY_LEVEL[75];
local own = { level = 75, skills = { [35] = base - 35, [36] = base - 25, [40] = base - 25 },
    buffs = {}, int = 50, mnd = 50, chr = 50, extra_accuracy = 0 };
local mob = { low = 75, high = 75, row = {
    levels = { [75] = { int = 50, mnd = 50, chr = 50 } }, ranks = {}, resist = {}, meva = {} } };

local function cast(school, spell)
    return magic.readout(own, mob, { known_inputs = false, schools = { [school] = { on = true, spell = spell } } })[1].low;
end

expect('Slow starts with a 50 percent roll and 75 percent land chance', cast('enfeebling', 'slow'), 75);
mob.row.meva = { earth = 50 };
mob.row.resist = { slow = 0 };
expect('Slow ignores elemental magic evasion even with no Resist Slow trait value', cast('enfeebling', 'slow'), 75);
mob.row.resist = { slow = 10 };
expect('Resist Slow still applies its separate 15 percent stop chance', cast('enfeebling', 'slow'), 63);
mob.row.resist = {};
mob.row.meva = { all = 10, status = 10, slow = 10, earth = 50 };
expect('Slow keeps base, all-status and effect-specific magic evasion', cast('enfeebling', 'slow'), 57);
mob.row.levels[75].meva = { earth = 100 };
expect('per-level elemental magic evasion follows the same trait rule', cast('enfeebling', 'slow'), 75);
mob.row.levels[75].meva = nil;
mob.row.meva = { light = 50 };
expect('Requiem has no associated resist trait and keeps elemental magic evasion', cast('singing', 'requiem'), 43);
mob.row.meva = { fire = 50, ice = 50, wind = 50, earth = 50, thunder = 50, water = 50 };
expect('damage spells still use elemental magic evasion', cast('elemental', 'tier1'), 25);

return MOCK.report();
