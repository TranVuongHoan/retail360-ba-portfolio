// R360 Power Query (M) - design only; not run in Power BI. One query per table; names match the DAX catalog (D09.09).
let
  Source = Csv.Document(File.Contents(Param_DataFolder & "\\raw_orders.csv"), [Delimiter=",", Encoding=65001]),
  Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
  Typed = Table.TransformColumnTypes(Promoted, {{"order_ts", type datetime}, {"payment_ts", type datetime}, {"release_ts", type datetime}, {"order_value", type number}, {"lines", Int64.Type}}),
  NoDuplicates = Table.Distinct(Typed, {"order_id"}),                                                      // C-01
  Channel = Table.ReplaceValue(NoDuplicates, "C&C", "Click and collect", Replacer.ReplaceValue, {"channel"}), // C-02 (repeat per variant, or merge a mapping table)
  AbsValue = Table.TransformColumns(Channel, {{"order_value", each if _ < 0 then -_ else _, type number}}),  // C-04
  Category = Table.ReplaceValue(AbsValue, null, "Unknown", Replacer.ReplaceValue, {"category_main"}),        // C-06
  Hours = Table.AddColumn(Category, "ProcessingHours", each Duration.TotalHours([release_ts] - [payment_ts]), type number),
  Renamed = Table.TransformColumnNames(Hours, each Text.Combine(List.Transform(Text.Split(_, "_"), Text.Proper)))
in
  Renamed


// Finance pack (wide) -> long: Transpose, Fill Down, Unpivot
let
  Source = Csv.Document(File.Contents(Param_DataFolder & "\\finance_pack_walkin_wide.csv"), [Delimiter=",", Encoding=65001]),
  Transposed = Table.Transpose(Source),                                  // months become rows
  Filled = Table.FillDown(Transposed, {"Column1"}),                      // quarter label only on first month of each group
  Back = Table.Transpose(Filled),
  Promoted = Table.PromoteHeaders(Table.Skip(Back, 1), [PromoteAllScalars=true]),
  Unpivoted = Table.UnpivotOtherColumns(Promoted, {"store_id", "store_name"}, "Month", "WalkinSalesAud"),
  Typed = Table.TransformColumnTypes(Unpivoted, {{"WalkinSalesAud", type number}})
in
  Typed
