from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class CompoundInterestRequest(BaseModel):
    principal: float
    annual_rate: float
    years: Optional[int] = 0
    months: Optional[int] = 0
    days: Optional[int] = 0

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.post("/calculate-compound-interest")
def calculate_compound_interest(request: CompoundInterestRequest):
    total_years = request.years + (request.months / 12) + (request.days / 365)
    
    rate = request.annual_rate / 100
    final_amount = request.principal * ((1 + rate) ** total_years)
    interest_earned = final_amount - request.principal
    
    return {
        "principal": request.principal,
        "annual_rate": request.annual_rate,
        "time_period": {
            "years": request.years,
            "months": request.months,
            "days": request.days,
            "total_years": round(total_years, 4)
        },
        "final_amount": round(final_amount, 2),
        "interest_earned": round(interest_earned, 2)
    }

@app.get("/calculator", response_class=HTMLResponse)
def get_calculator():
    html_content = """
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Bileşik Faiz Hesaplayıcı</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }
            
            .container {
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                padding: 40px;
                max-width: 600px;
                width: 100%;
            }
            
            h1 {
                color: #333;
                text-align: center;
                margin-bottom: 30px;
                font-size: 28px;
            }
            
            .form-group {
                margin-bottom: 20px;
            }
            
            label {
                display: block;
                color: #555;
                font-weight: 600;
                margin-bottom: 8px;
                font-size: 14px;
            }
            
            input {
                width: 100%;
                padding: 12px;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                font-size: 16px;
                transition: border-color 0.3s;
            }
            
            input:focus {
                outline: none;
                border-color: #667eea;
            }
            
            .time-inputs {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 10px;
            }
            
            .time-inputs .form-group {
                margin-bottom: 0;
            }
            
            button {
                width: 100%;
                padding: 15px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 18px;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.2s, box-shadow 0.2s;
                margin-top: 10px;
            }
            
            button:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
            }
            
            button:active {
                transform: translateY(0);
            }
            
            .result {
                margin-top: 30px;
                padding: 25px;
                background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
                border-radius: 12px;
                display: none;
            }
            
            .result.show {
                display: block;
                animation: slideIn 0.5s ease;
            }
            
            @keyframes slideIn {
                from {
                    opacity: 0;
                    transform: translateY(-20px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }
            
            .result h2 {
                color: #333;
                margin-bottom: 15px;
                font-size: 22px;
            }
            
            .result-item {
                display: flex;
                justify-content: space-between;
                padding: 10px 0;
                border-bottom: 1px solid rgba(0, 0, 0, 0.1);
            }
            
            .result-item:last-child {
                border-bottom: none;
            }
            
            .result-label {
                color: #555;
                font-weight: 500;
            }
            
            .result-value {
                color: #333;
                font-weight: 700;
                font-size: 18px;
            }
            
            .result-value.highlight {
                color: #667eea;
                font-size: 24px;
            }
            
            .error {
                color: #e74c3c;
                text-align: center;
                margin-top: 15px;
                display: none;
            }
            
            .error.show {
                display: block;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>💰 Bileşik Faiz Hesaplayıcı</h1>
            
            <form id="calculatorForm">
                <div class="form-group">
                    <label for="principal">Ana Para (₺)</label>
                    <input type="number" id="principal" step="0.01" min="0" required placeholder="Örn: 10000">
                </div>
                
                <div class="form-group">
                    <label for="rate">Yıllık Faiz Oranı (%)</label>
                    <input type="number" id="rate" step="0.01" min="0" max="100" required placeholder="Örn: 15">
                </div>
                
                <div class="form-group">
                    <label>Süre</label>
                    <div class="time-inputs">
                        <div class="form-group">
                            <label for="years">Yıl</label>
                            <input type="number" id="years" min="0" value="0" placeholder="0">
                        </div>
                        <div class="form-group">
                            <label for="months">Ay</label>
                            <input type="number" id="months" min="0" max="11" value="0" placeholder="0">
                        </div>
                        <div class="form-group">
                            <label for="days">Gün</label>
                            <input type="number" id="days" min="0" max="364" value="0" placeholder="0">
                        </div>
                    </div>
                </div>
                
                <button type="submit">Hesapla</button>
            </form>
            
            <div class="error" id="error"></div>
            
            <div class="result" id="result">
                <h2>📊 Hesaplama Sonucu</h2>
                <div class="result-item">
                    <span class="result-label">Ana Para:</span>
                    <span class="result-value" id="resultPrincipal">-</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Faiz Oranı:</span>
                    <span class="result-value" id="resultRate">-</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Süre:</span>
                    <span class="result-value" id="resultTime">-</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Kazanılan Faiz:</span>
                    <span class="result-value highlight" id="resultInterest">-</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Toplam Tutar:</span>
                    <span class="result-value highlight" id="resultTotal">-</span>
                </div>
            </div>
        </div>
        
        <script>
            document.getElementById('calculatorForm').addEventListener('submit', async (e) => {
                e.preventDefault();
                
                const principal = parseFloat(document.getElementById('principal').value);
                const rate = parseFloat(document.getElementById('rate').value);
                const years = parseInt(document.getElementById('years').value) || 0;
                const months = parseInt(document.getElementById('months').value) || 0;
                const days = parseInt(document.getElementById('days').value) || 0;
                
                const errorDiv = document.getElementById('error');
                const resultDiv = document.getElementById('result');
                
                errorDiv.classList.remove('show');
                resultDiv.classList.remove('show');
                
                if (years === 0 && months === 0 && days === 0) {
                    errorDiv.textContent = 'Lütfen en az bir süre değeri girin (yıl, ay veya gün)';
                    errorDiv.classList.add('show');
                    return;
                }
                
                try {
                    const response = await fetch('/calculate-compound-interest', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({
                            principal: principal,
                            annual_rate: rate,
                            years: years,
                            months: months,
                            days: days
                        })
                    });
                    
                    if (!response.ok) {
                        throw new Error('Hesaplama hatası');
                    }
                    
                    const data = await response.json();
                    
                    document.getElementById('resultPrincipal').textContent = 
                        new Intl.NumberFormat('tr-TR', { style: 'currency', currency: 'TRY' }).format(data.principal);
                    document.getElementById('resultRate').textContent = data.annual_rate + '%';
                    
                    let timeText = '';
                    if (data.time_period.years > 0) timeText += data.time_period.years + ' yıl ';
                    if (data.time_period.months > 0) timeText += data.time_period.months + ' ay ';
                    if (data.time_period.days > 0) timeText += data.time_period.days + ' gün';
                    document.getElementById('resultTime').textContent = timeText.trim();
                    
                    document.getElementById('resultInterest').textContent = 
                        new Intl.NumberFormat('tr-TR', { style: 'currency', currency: 'TRY' }).format(data.interest_earned);
                    document.getElementById('resultTotal').textContent = 
                        new Intl.NumberFormat('tr-TR', { style: 'currency', currency: 'TRY' }).format(data.final_amount);
                    
                    resultDiv.classList.add('show');
                } catch (error) {
                    errorDiv.textContent = 'Bir hata oluştu. Lütfen tekrar deneyin.';
                    errorDiv.classList.add('show');
                }
            });
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)
