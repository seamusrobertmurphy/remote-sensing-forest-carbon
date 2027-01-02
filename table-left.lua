-- Set every numbered table left in the Word files, because Quarto centres each cell of a numbered table by default.
local function left(el) if el.identifier:match("^tbl%-") then el.attributes["tbl-align"] = "left"; return el end end
return { { Div = left, FloatRefTarget = left } }
