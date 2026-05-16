[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$base = 'https://datacenter-web.eastmoney.com/api/data/v1/get'
$params = 'reportName=LHB_SINGLEDAY&columns=ALL&sortColumns=TRADE_DATE&sortTypes=-1&pageSize=3&pageNumber=1'
$url = $base + '?' + $params
Write-Output 'URL: ' + $url
try {
    $response = Invoke-WebRequest -Uri $url -UseBasicParsing
    Write-Output 'Status: ' + $response.StatusCode
    $obj = $response.Content | ConvertFrom-Json
    Write-Output 'Success: ' + $obj.success
    Write-Output 'Message: ' + $obj.message
    Write-Output '---'
    Write-Output $response.Content.Substring(0, [Math]::Min(3000, $response.Content.Length))
} catch {
    Write-Output 'ERROR: ' + $_.Exception.Message
}
