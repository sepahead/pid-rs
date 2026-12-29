-- Emit one canonical Markdown body. The TeX cover supplies the same title and byline.
function Pandoc(doc)
  if doc.blocks[1].t ~= "Header" or pandoc.utils.stringify(doc.blocks[1]) ~= "Mathematical results guide for December 2026" then
    error("unexpected current guide title")
  end
  if pandoc.utils.stringify(doc.blocks[2]) ~= "Sepehr Mahmoudian · 29 December 2026" then
    error("unexpected current guide byline")
  end
  doc.blocks:remove(1)
  doc.blocks:remove(1)
  return doc:walk({
    Header = function(el) el.level = el.level - 1; return el end,
    HorizontalRule = function() return pandoc.RawBlock("latex", "\\clearpage") end,
    Image = function(image)
      local figures = {
        ["audit/research/wrist-command/figures/wrist-record.svg"] = "wrist-record.pdf",
        ["audit/research/wrist-command/figures/wrist-labels.svg"] = "wrist-labels.pdf",
        ["audit/research/wrist-command/figures/wrist-rejection.svg"] = "wrist-rejection.pdf",
        ["audit/research/spiking-readout/figures/readout-step.svg"] = "readout-step.pdf",
        ["audit/research/spiking-readout/figures/readout-grid.svg"] = "readout-grid.pdf",
        ["audit/research/spiking-readout/figures/readout-gap.svg"] = "readout-gap.pdf",
        ["audit/research/spiking-readout/figures/readout-prices.svg"] = "readout-prices.pdf",
        ["audit/research/spiking-readout/figures/readout-availability.svg"] = "readout-availability.pdf",
        ["audit/research/spiking-readout/figures/readout-loss.svg"] = "readout-loss.pdf",
        ["audit/research/spiking-readout/figures/readout-motion.svg"] = "readout-motion.pdf",
        ["audit/research/component-bounds/figures/component-precision.svg"] = "component-precision.pdf",
        ["audit/research/recorded-imaging/figures/trace-forecast.svg"] = "trace-forecast.pdf",
        ["audit/research/recorded-imaging/figures/stored-action.svg"] = "stored-action.pdf",
        ["audit/research/recorded-imaging/figures/face-forecast.svg"] = "face-forecast.pdf",
        ["audit/research/recorded-imaging/figures/contrast-bands.svg"] = "contrast-bands.pdf",
        ["audit/research/partition-agreement/figures/renaming.svg"] = "renaming.pdf",
        ["audit/research/partition-agreement/figures/robot-labels.svg"] = "robot-labels.pdf",
        ["audit/research/categorical-decoded-inversion/figures/count-rules.svg"] = "count-rules.pdf",
        ["audit/research/categorical-decoded-inversion/figures/middle-source.svg"] = "middle-source.pdf",
        ["audit/research/categorical-decoded-inversion/figures/small-sign.svg"] = "small-sign.pdf",
        ["audit/research/partition-agreement/figures/matching.svg"] = "matching.pdf",
        ["audit/research/wrist-command/figures/world-returns.svg"] = "world-returns.pdf",
        ["audit/research/wrist-command/figures/switch-histories.svg"] = "switch-histories.pdf",
        ["audit/research/wrist-command/figures/earliest-fields.svg"] = "earliest-fields.pdf",
        ["audit/research/result-map/figures/room-match.svg"] = "room-match.pdf",
        ["audit/research/partition-agreement/figures/spike-agreement.svg"] = "spike-agreement.pdf",
        ["audit/research/symmetric-response/figures/symmetric-response.svg"] = "symmetric-response.pdf",
        ["audit/research/symmetric-response/figures/equal-information.svg"] = "equal-information.pdf",
        ["audit/research/symmetric-response/figures/contextual-cost.svg"] = "contextual-cost.pdf",
        ["audit/research/categorical-agreement-and-test-size/noisy-parity/figures/counts-and-implications.svg"] = "counts-and-implications.pdf",
        ["audit/research/independent-label-shared-exclusions/figures/label-gap.svg"] = "label-gap.pdf",
        ["audit/research/signed-motion-marginal-envelopes/figures/motion-groups.svg"] = "motion-groups.pdf",
        ["audit/research/recorded-light-and-motion/figures/measured-light-and-motion.svg"] = "measured-light-and-motion.pdf",
        ["audit/research/robot-wrist-copied-target/figures/force-copy-atoms.svg"] = "force-copy-atoms.pdf",
        ["audit/research/dendritic-stimulus-resolution/figures/five-contributions.svg"] = "five-contributions.pdf",
        ["audit/research/categorical-agreement-and-test-size/figures/query-agreement.svg"] = "query-agreement.pdf",
        ["audit/research/categorical-decoded-inversion/figures/count-products.svg"] = "count-products.pdf",
        ["audit/research/categorical-count-order/figures/count-order-chains.svg"] = "count-order-chains.pdf",
        ["audit/research/categorical-target-replacement/figures/replacement-thresholds.svg"] = "replacement-thresholds.pdf",
        ["audit/research/independent-categorical-order/figures/product-source-counts.svg"] = "product-source-counts.pdf",
        ["audit/research/categorical-counted-events/figures/counted-event-example.svg"] = "counted-event-example.pdf",
        ["audit/research/categorical-whole-count-input/figures/count-input-boundaries.svg"] = "count-input-boundaries.pdf",
        ["audit/research/categorical-third-source-budget-sharpness/figures/copy-target-counts.svg"] = "copy-target-counts.pdf",
        ["audit/research/angular-ray-monotonicity/figures/angular-ray-thresholds.svg"] = "angular-ray-thresholds.pdf",
        ["audit/research/signed-log-certificate-enclosure/figures/intervals.svg"] = "intervals.pdf",
        ["audit/research/nested-categorical-sources/figures/partitions-and-margin.svg"] = "partitions-and-margin.pdf",
        ["audit/research/strict-neighbour-count-geometry/figures/counts-and-distances.svg"] = "counts-and-distances.pdf"
      }
      local target = figures[image.src]
      if not target then error("unregistered current-guide figure: " .. image.src) end
      local height = image.src:match("^audit/research/symmetric%-response/") and "0.40" or "0.25"
      if target == "renaming.pdf" or target == "robot-labels.pdf" then height = "0.40" end
      if target == "count-rules.pdf" or target == "middle-source.pdf" then height = "0.40" end
      if target == "small-sign.pdf" then height = "0.40" end
      if target:match("^wrist%-") or target:match("^readout%-") then height = "0.47" end
      if target == "world-returns.pdf" or target == "switch-histories.pdf" or
         target == "earliest-fields.pdf" or target == "room-match.pdf" then height = "0.47" end
      if target == "trace-forecast.pdf" or target == "face-forecast.pdf" or
         target == "stored-action.pdf" then height = "0.40" end
      return pandoc.RawInline("latex", "\\href{https://github.com/sepahead/pid-rs/blob/main/" ..
        image.src .. "}{\\includegraphics[width=0.94\\linewidth,height=" .. height .. "\\textheight,keepaspectratio]{" .. target .. "}}")
    end,
    Link = function(link)
      if not link.target:match("^https://") then
        if not link.target:match("^[%w_/%-%.]+$") or link.target:find("..",1,true) then
          error("unexpected relative current-guide link: " .. link.target)
        end
        link.target = "https://github.com/sepahead/pid-rs/blob/main/" .. link.target
      end
      return link
    end
  })
end
