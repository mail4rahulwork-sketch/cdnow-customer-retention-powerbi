// Customers grouped by days to second order, with 18-month orders and revenue
let
    Source = Csv.Document(Web.Contents("https://raw.githubusercontent.com/mail4rahulwork-sketch/cdnow-customer-retention-powerbi/main/data/second_order.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"Cohort", type text}, {"FirstOrder", type text}, {"SecondOrder", type text}, {"Customers", Int64.Type}, {"Orders", Int64.Type}, {"Revenue", Currency.Type}})
in
    Typed
