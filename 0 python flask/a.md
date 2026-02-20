<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NewJeans Page</title>
    <style>
        .webp-images {
            width: 400px; /* 원하는 너비로 설정 */
            height: auto; /* 높이 자동으로 조정 */
            margin: 100px;
        }
        .intro-text {
            font-size: 32px; /* 글자 크기 20px */
            font-family: Arial, sans-serif; /* 글꼴 Arial */
        }
        .container1 {
            position: absolute;
            width: 200px;
            height: 100px;
            border: 5px solid #ccc; /* 테두리를 설정 */
        }
        .absolute-text {
            position: absolute;
            top: -5px;
            left: 55px;
            font-size: 32px;
        }
    </style>
</head>
<body>
    <h1>NewJeans's album</h1>
    <img src="{{ url_for('static', filename='images/album-New Jeans.jpg') }}" alt="Images webp" class="webp-images">
    <img src="{{ url_for('static', filename='images/album-OMG.jpg') }}" alt="Images webp" class="webp-images">
    <img src="{{ url_for('static', filename='images/album-Get Up.webp') }}" alt="Images webp" class="webp-images">
    
    <div class="container1" style="left: 190px;">
        <p style="color: rgb(103, 103, 230);" class="absolute-text"><a href="/New Jeans/" style="text-decoration: none;"></a>New Jeans</p>
    </div>
    <div class="container1" style="left: 800px;">
        <p style="color: rgb(157, 99, 184); left: 60px;" class="absolute-text"><a href="/hyein/" style="text-decoration: none;"></a>hyein</p>
    </div>
    <div class="container1" style="left: 1594px;">
        <p style="color: rgb(157, 99, 184); left: 60px;" class="absolute-text"><a href="/hyein/" style="text-decoration: none;"></a>hyein</p>
    </div>

    <img src="{{ url_for('static', filename='images/album-NJWMX.webp') }}" alt="Images webp" class="webp-images">
    <img src="{{ url_for('static', filename='images/album-How Sweet.webp') }}" alt="Images webp" class="webp-images">
    <img src="{{ url_for('static', filename='images/album-Supernatural.webp') }}" alt="Images webp" class="webp-images">

    <div class="container1" style="left: 80px;">
        <p style="color: rgb(103, 103, 230); left: 62px;" class="absolute-text"><a href="/minji/" style="text-decoration: none;">minji</p>
    </div>
    <div class="container1" style="left: 455px;">
        <p style="color: rgb(173, 83, 143);" class="absolute-text"><a href="/hanni/" style="text-decoration: none;"></a>hanni</p>
    </div>
    <div class="container1" style="left: 835px;">
        <p style="color: rgb(169, 187, 5); left: 45px;" class="absolute-text"><a href="/danielle/" style="text-decoration: none;"></a>danielle</p>
    </div>
    
</body>
</html>