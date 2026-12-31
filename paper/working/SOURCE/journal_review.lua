-- Anonymous journal manuscript only. Keep the document's body font and
-- line spacing, including in table cells and the figure caption.
local widths = {
  [1] = {.18, .82},
  [2] = {.36, .24, .40},
  [3] = {.17, .83},
}

local function raw(s) return pandoc.RawBlock('latex', s) end
local function latex(block) return pandoc.write(pandoc.Pandoc({block}), 'latex') end

function Pandoc(doc)
  -- Conventional first-line indents replace the reading copy's extra
  -- paragraph gaps. Neither the body font nor double line spacing changes.
  -- Two ems accommodate every reference number without a wide empty gutter.
  -- Pandoc sets each reference in a box that cannot cross a page, which leaves
  -- part-empty pages. Set each as a hanging paragraph instead.
  doc.blocks:insert(1, raw([[\setlength{\parskip}{0pt}
\setlength{\parindent}{1.5em}
\setlength{\csllabelwidth}{2em}
\renewcommand{\CSLLeftMargin}[1]{\noindent\hangindent=\csllabelwidth\hangafter=1\makebox[\csllabelwidth][l]{#1}}
\renewcommand{\CSLRightInline}[1]{#1\par}]]))
  return doc
end

local function journal_table(number, caption, tbl)
  local sizes = widths[number]
  if sizes and #sizes == #tbl.colspecs then
    for j, w in ipairs(sizes) do tbl.colspecs[j][2] = w end
  else
    for j = 1, #tbl.colspecs do tbl.colspecs[j][2] = 1 / #tbl.colspecs end
  end
  -- Allow long schema names to wrap at camel-case boundaries without
  -- printing a hyphen that could be mistaken for part of the identifier.
  tbl = tbl:walk({Str = function(s)
    if not s.text:match('%l%u') then return end
    local parts = pandoc.List()
    for word in s.text:gsub('(%l)(%u)', '%1 %2'):gmatch('%S+') do
      if #parts > 0 then parts:insert(pandoc.RawInline('latex', '\\allowbreak{}')) end
      parts:insert(pandoc.Str(word))
    end
    return parts
  end})
  -- Keep Pandoc's longtable, which can break between rows. The manuscript
  -- already numbers its captions. Put each in the first header so it stays
  -- with the first row and only the column labels repeat on later pages.
  local tex = latex(tbl)
  local first = assert(tex:find('\\toprule', 1, true), 'missing Pandoc table header')
  local last = assert(tex:find('\\endhead', first, true), 'missing Pandoc endhead')
  local title = '\\multicolumn{' .. #tbl.colspecs .. '}{@{}p{\\linewidth}@{}}{' ..
                latex(caption) .. '} \\\\\n'
  return raw(tex:sub(1,first-1) .. title .. tex:sub(first,last-1) ..
             '\\endfirsthead\n' .. tex:sub(first))
end

-- A DOI printed as one unbreakable word often takes a line of its own in
-- the double-spaced reference list. Let it break like any other URL.
function Link(link)
  local doi = link.target:match('^https://doi%.org/(.+)$')
  if doi and pandoc.utils.stringify(link.content) == doi and not doi:find('[%%#\\{}~^ ]') then
    return pandoc.RawInline('latex', '\\href{' .. link.target .. '}{\\nolinkurl{' .. doi .. '}}')
  end
end

-- The reference style prints the resolver before the DOI as plain text, which
-- cannot break and can push a line past the margin. Set the pair as one URL.
function Inlines(inlines)
  local resolver = 'https://doi.org/'
  local out, i = pandoc.List(), 1
  while i <= #inlines do
    local a, b = inlines[i], inlines[i+1]
    if a.t == 'Str' and a.text:sub(-#resolver) == resolver and b and b.t == 'RawInline'
       and b.text:sub(1, #resolver + 6) == '\\href{' .. resolver then
      local before = a.text:sub(1, -#resolver - 1)
      if #before > 0 then out:insert(pandoc.Str(before)) end
      local opened = '}{\\nolinkurl{'
      local at = assert(b.text:find(opened, 1, true), 'unexpected DOI link')
      out:insert(pandoc.RawInline('latex', b.text:sub(1, at + #opened - 1) .. resolver .. b.text:sub(at + #opened)))
      i = i + 2
    else
      out:insert(a)
      i = i + 1
    end
  end
  return out
end

function Blocks(blocks)
  local out, i = pandoc.List(), 1
  while i <= #blocks do
    local b, following = blocks[i], blocks[i+1]
    local label = b.t == 'Para' and pandoc.utils.stringify(b) or ''
    local number = label:match('^Table (%d+)%.')
    if number and following and following.t == 'Table' then
      out:insert(journal_table(tonumber(number), b, following))
      i = i + 1
    elseif label:match('^Figure %d+%.') and following and following.t == 'Para'
           and #following.content == 1 and following.content[1].t == 'Image' then
      local image = following.content[1]
      image.src = image.src:gsub('%.svg$', '.pdf')
      image.attributes.width = '100%'
      -- setspace normally resets floats to single spacing.
      out:insert(raw([[\edef\journalstretch{\baselinestretch}
\begin{figure}[tp]\setstretch{\journalstretch}]]))
      out:insert(b)
      out:insert(following)
      out:insert(raw('\\end{figure}'))
      i = i + 1
    elseif b.t == 'Header' and b.level == 1 then
      out:insert(raw([[\begingroup\raggedright\hyphenpenalty=10000\exhyphenpenalty=10000]]))
      out:insert(b)
      out:insert(raw('\\endgroup'))
    else
      if b.t == 'Header' and b.level == 2 then out:insert(raw('\\FloatBarrier')) end
      out:insert(b)
    end
    i = i + 1
  end
  return out
end
