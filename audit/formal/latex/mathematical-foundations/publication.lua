-- The single scientific text supplies both the reader pages and this PDF.
function Pandoc(doc)
  if doc.blocks[1].t ~= "Header" or pandoc.utils.stringify(doc.blocks[1]) ~= "Mathematical foundations of shared exclusions" then
    error("unexpected foundation title")
  end
  if pandoc.utils.stringify(doc.blocks[2]) ~= "Sepehr Mahmoudian · Revised 28 December 2026" then
    error("unexpected foundation byline")
  end
  doc.blocks:remove(1)
  doc.blocks:remove(1)
  return doc:walk({
    Header = function(el)
      el.level = el.level - 1
      return {pandoc.RawBlock("latex", "\\Needspace{6\\baselineskip}"), el}
    end,
    HorizontalRule = function() return pandoc.RawBlock("latex", "\\clearpage") end,
    Image = function(image)
      local files = {
        ["reading/methods.svg"]="methods.pdf",
        ["audit/formal/latex/figures/sxpid3-source-marginal-and-bounded-audit/audit-coordinate-crosswalk.svg"]="audit-coordinate-crosswalk.pdf",
        ["audit/formal/latex/figures/mathematical-results-guide/common-radius-small-ball-bridge.svg"]="common-radius-small-ball-bridge.pdf"
      }
      local target = files[image.src]
      if not target then error("unexpected figure " .. image.src) end
      return pandoc.RawInline("latex", "\\href{https://github.com/sepahead/pid-rs/blob/main/" ..
        image.src .. "}{\\includegraphics[width=0.96\\linewidth,height=0.45\\textheight,keepaspectratio]{" .. target .. "}}")
    end,
    RawInline = function(el)
      if el.format=="html" and el.text=="<br>" then return pandoc.Space() end
      error("unexpected raw inline " .. el.text)
    end,
    Code = function(el)
      if el.text:match("^[%w_%.%-/]+$") then
        return pandoc.RawInline("latex", "\\nolinkurl{" .. el.text .. "}")
      end
    end,
    Link = function(link)
      if not link.target:match("^https://") then
        if not link.target:match("^[%w_/%-%.]+$") or link.target:find("..",1,true) then
          error("unexpected foundation link: " .. link.target)
        end
        link.target = "https://github.com/sepahead/pid-rs/blob/main/" .. link.target
      end
      return link
    end
  })
end
