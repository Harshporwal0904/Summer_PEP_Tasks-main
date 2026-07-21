-- SQL Assessment Answers

-- Q1
SELECT u.UserName, r.RestaurantName, o.BillAmount
FROM Orders o
JOIN Users u ON o.UserID=u.UserID
JOIN Restaurants r ON o.RestaurantID=r.RestaurantID;

-- Q2
SELECT DISTINCT r.RestaurantName
FROM Restaurants r
JOIN Orders o ON r.RestaurantID=o.RestaurantID
JOIN Deliveries d ON o.OrderID=d.OrderID;

-- Q3
SELECT o.OrderID, u.UserName
FROM Orders o
JOIN Users u ON o.UserID=u.UserID
JOIN Deliveries d ON o.OrderID=d.OrderID
WHERE d.DeliveryTimeMinutes>35;

-- Q4
SELECT u.UserName, SUM(o.BillAmount) AS TotalSpent
FROM Users u
JOIN Orders o ON u.UserID=o.UserID
GROUP BY u.UserID,u.UserName;

-- Q5
SELECT u.UserName, COUNT(o.OrderID) AS OrderCount
FROM Users u
LEFT JOIN Orders o ON u.UserID=o.UserID
GROUP BY u.UserID,u.UserName;

-- Q6
SELECT r.RestaurantName, SUM(o.BillAmount) AS TotalRevenue
FROM Restaurants r
JOIN Orders o ON r.RestaurantID=o.RestaurantID
JOIN Users u ON o.UserID=u.UserID
WHERE u.City='Delhi'
GROUP BY r.RestaurantID,r.RestaurantName
HAVING SUM(o.BillAmount)>5000;

-- Q7
SELECT r.RestaurantName, COUNT(*) AS CancelledOrders
FROM Restaurants r
JOIN Orders o ON r.RestaurantID=o.RestaurantID
JOIN Deliveries d ON o.OrderID=d.OrderID
WHERE d.DeliveryStatus='Cancelled'
GROUP BY r.RestaurantID,r.RestaurantName;

-- Q8
SELECT u.UserName, u.City
FROM Users u
JOIN Orders o ON u.UserID=o.UserID
WHERE o.BillAmount>(SELECT AVG(BillAmount) FROM Orders);

-- Q9
SELECT r.Cuisine, AVG(d.DeliveryTimeMinutes) AS AvgDeliveryTime
FROM Restaurants r
JOIN Orders o ON r.RestaurantID=o.RestaurantID
JOIN Deliveries d ON o.OrderID=d.OrderID
GROUP BY r.Cuisine
HAVING AVG(r.Rating)>4.0;

-- Q10
SELECT r.Cuisine,
       r.RestaurantName,
       COUNT(o.OrderID) AS OrderCount,
       RANK() OVER(PARTITION BY r.Cuisine ORDER BY COUNT(o.OrderID) DESC) AS RestaurantRank
FROM Restaurants r
LEFT JOIN Orders o ON r.RestaurantID=o.RestaurantID
GROUP BY r.Cuisine,r.RestaurantName;
