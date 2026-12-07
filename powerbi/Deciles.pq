// Revenue by customer spend decile (10 = top 10%)
let
    Source = Csv.Document(Web.Contents("https://raw.githubusercontent.com/mail4rahulwork-sketch/cdnow-customer-retention-powerbi/main/data/deciles.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"Decile", Int64.Type}, {"Customers", Int64.Type}, {"Revenue", Currency.Type}})
in
    Typed
