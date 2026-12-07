// Monthly activity by first-purchase cohort and first order band
let
    Source = Csv.Document(Web.Contents("https://raw.githubusercontent.com/mail4rahulwork-sketch/cdnow-customer-retention-powerbi/main/data/monthly.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"Cohort", type text}, {"FirstOrder", type text}, {"Month", type text}, {"ActiveCustomers", Int64.Type}, {"Orders", Int64.Type}, {"Revenue", Currency.Type}}),
    MonthDate = Table.AddColumn(Typed, "MonthDate", each Date.FromText([Month] & "-01"), type date)
in
    MonthDate
